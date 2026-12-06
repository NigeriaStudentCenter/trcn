#!/usr/bin/env python3
"""Build downloadable Excel/Word templates from ```howto blocks in course Markdown.

Each block with a `file:` name becomes assets/templates/<file>.xlsx (app: excel)
or <file>.docx (app: word), built from exactly the same steps the on-screen
animation plays, so what teachers watch is what they download.

Usage: python3 tools/build_templates.py [content dirs...]
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "templates"
BLOCK = re.compile(r"```howto\s*\n(.*?)```", re.S)


def parse(src):
    parts = re.split(r"\n-{3,}\s*\n", src, maxsplit=1)
    head, body = parts[0], parts[1] if len(parts) > 1 else ""
    meta = dict(m.groups() for m in re.finditer(r"^(\w+):\s*(.*)$", head, re.M))
    steps = []
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        cmd = line.split(" | ", 1)[0].strip()
        op, _, arg = cmd.partition(" ")
        steps.append((op.lower(), arg.strip()))
    return {k.lower(): v.strip() for k, v in meta.items()}, steps


def cells(rng, ws):
    if re.fullmatch(r"[A-Z]+:[A-Z]+", rng.upper()):
        a, b = rng.upper().split(":")
        return [(r, c) for r in range(1, max(ws.max_row, 30) + 1)
                for c in range(column_index_from_string(a), column_index_from_string(b) + 1)]
    got = ws[rng.upper()]
    if not isinstance(got, tuple):
        return [(got.row, got.column)]
    return [(c.row, c.column) for row in got for c in (row if isinstance(row, tuple) else (row,))]


def val(v):
    """Store plain numbers as numbers so SUM/AVERAGE work; keep codes like 007 as text."""
    t = v.strip().replace(",", "") if re.fullmatch(r"-?[\d,]+(\.\d+)?", v.strip()) else None
    if t is None or (len(t) > 1 and t.startswith("0") and not t.startswith("0.")):
        return v
    return float(t) if "." in t else int(t)


def build_excel(steps, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    thin = Side(style="thin", color="94A3B8")
    for op, arg in steps:
        parts = arg.split()
        if op == "type" and parts:
            ws[parts[0].upper()] = val(arg[len(parts[0]):].strip())
        elif op == "row" and parts:
            start = ws[parts[0].upper()]
            for n, v in enumerate(x.strip() for x in arg[len(parts[0]):].split(";")):
                ws.cell(row=start.row, column=start.column + n, value=val(v))
        elif op in ("bold", "fill", "wrap", "border") and parts:
            for r, c in cells(parts[0], ws):
                cell = ws.cell(row=r, column=c)
                if op == "bold":
                    cell.font = Font(bold=True)
                elif op == "fill":
                    cell.fill = PatternFill("solid", fgColor=(parts[1] if len(parts) > 1 else "#FDE68A").lstrip("#"))
                elif op == "wrap":
                    cell.alignment = Alignment(wrap_text=True, vertical="top")
                else:
                    cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
        elif op == "width" and parts:
            a, _, b = parts[0].upper().partition(":")
            for c in range(column_index_from_string(a), column_index_from_string(b or a) + 1):
                ws.column_dimensions[get_column_letter(c)].width = float(parts[1]) if len(parts) > 1 else 18
        elif op == "freeze":
            ws.freeze_panes = (parts[0] if parts else "A2").upper()
        elif op == "dropdown" and len(parts) > 1:
            items = ",".join(x.strip() for x in arg[len(parts[0]):].split(","))
            dv = DataValidation(type="list", formula1='"' + items + '"', allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(parts[0].upper())
        elif op == "filter" and parts:
            ws.auto_filter.ref = parts[0].upper()
    wb.save(path)


def build_word(steps, path):
    doc = Document()
    last = None
    table = None
    since = []  # paragraphs and tables added since the last "size" step
    for op, arg in steps:
        n_before = len(doc.paragraphs) + len(doc.tables)
        if op == "heading":
            last = doc.add_heading(arg, level=1)
        elif op == "para":
            last = doc.add_paragraph(arg)
        elif op == "bullet":
            last = doc.add_paragraph(arg, style="List Bullet")
        elif op == "line":
            last = doc.add_paragraph(arg)
        elif op == "table":
            heads = [h.strip() for h in arg.split(";")]
            table = doc.add_table(rows=1, cols=len(heads))
            table.style = "Table Grid"
            for n, h in enumerate(heads):
                table.rows[0].cells[n].text = h
                for run in table.rows[0].cells[n].paragraphs[0].runs:
                    run.font.bold = True
            last = None
        elif op == "trow" and table is not None:
            row = table.add_row().cells
            for n, v in enumerate(x.strip() for x in arg.split(";")):
                if n < len(row):
                    row[n].text = v
        elif op == "bold" and last is not None:
            for run in last.runs:
                run.font.bold = True
        elif op == "center" and last is not None:
            last.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif op == "size" and since:
            pt = Pt(float(arg.split()[0]) if arg else 14)
            for item in since:
                paras = [p for row in item.rows for c in row.cells for p in c.paragraphs] if hasattr(item, "rows") else [item]
                for para in paras:
                    for run in para.runs:
                        run.font.size = pt
            since = []
        elif op == "landscape":
            sec = doc.sections[-1]
            sec.orientation = WD_ORIENT.LANDSCAPE
            sec.page_width, sec.page_height = sec.page_height, sec.page_width
        if op in ("heading", "para", "bullet", "line") and last is not None:
            since.append(last)
        elif op == "table" and table is not None:
            since.append(table)
    doc.save(path)


def main():
    dirs = [Path(d) for d in sys.argv[1:]] or [ROOT / "content" / d for d in ("raw", "raw-leadership", "raw-ske")]
    OUT.mkdir(parents=True, exist_ok=True)
    made = {}
    for d in dirs:
        for f in sorted(d.glob("*.md")) if d.exists() else []:
            for m in BLOCK.finditer(f.read_text(encoding="utf-8")):
                meta, steps = parse(m.group(1))
                name, app = meta.get("file"), meta.get("app", "excel").lower()
                if not name or app not in ("excel", "word"):
                    continue
                name = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")
                path = OUT / f"{name}.{'xlsx' if app == 'excel' else 'docx'}"
                (build_excel if app == "excel" else build_word)(steps, path)
                made[path.name] = f.name
    for k, v in sorted(made.items()):
        print(f"{k:50s} <- {v}")
    print(f"{len(made)} templates in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
