#!/usr/bin/env python3
"""Build content/modules.json from the TRCN CPD Markdown exports.

Input:  content/raw/  containing either
          - one Markdown file per domain (all tabs exported together), or
          - one Markdown file per tab (any names).
Output: content/modules.json   (full course)
        content/demo.json      (one sample module per domain, for the demo site)

Each module keeps the raw Markdown of every section, plus structured data the
front end makes interactive: stage expectations, outcomes, activities, video
scenes and pause points, knowledge check, glossary.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
LEADERSHIP = "--leadership" in sys.argv
RAW = Path(ARGS[0]) if ARGS else ROOT / "content" / ("raw-leadership" if LEADERSHIP else "raw")
OUT = ROOT / "content"
PREFIX = "L" if LEADERSHIP else ""

STAGES = ["Beginner", "Proficient", "Mentor", "Distinguished"]
DOMAIN_NAMES = {
    1: "Professional Knowledge",
    2: "Professional Practice",
    3: "Professional Conduct",
    4: "Professional Membership Obligations",
}
LEAD_DOMAIN_NAMES = {
    1: "Promote School Improvement and Innovation",
    2: "Lead Learning and Teaching",
    3: "Enhance School Operations",
    4: "The School as the Community's Learning Hub",
    5: "Advance Lifelong Learning",
}
DEMO_MODULES = ["1.1", "2.17", "3.7", "4.14"]
LEAD_DEMO_MODULES = ["L1.1", "L1.2", "L2.1"]
if LEADERSHIP:
    DOMAIN_NAMES, DEMO_MODULES = LEAD_DOMAIN_NAMES, LEAD_DEMO_MODULES

MODULE_RE = re.compile(r"^# Module L?(\d+)\.(\d+):\s*(.+?)\s*$", re.M)
SECTION_RE = re.compile(r"^## (\d+)\.\s*(.+?)\s*$", re.M)


def clean(s: str) -> str:
    """Remove Markdown escapes and emphasis markers for plain-text fields."""
    s = re.sub(r"\\([\\_\[\]\*`#|.!-])", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", s)
    return s.strip()


def split_row(line: str):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip() for c in cells]


def tables(md: str):
    """Yield (header, rows) for every pipe table, with the heading above it."""
    lines = md.splitlines()
    i = 0
    last_heading = ""
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("#"):
            last_heading = ln.lstrip("#").strip()
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            header = split_row(ln)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            yield last_heading, header, rows
            continue
        i += 1


def stage_of(label: str):
    """Map a stage label to the list of stages it covers."""
    t = clean(label).lower()
    if "all" in t:
        return STAGES[:]
    found = [s for s in STAGES if s.lower() in t]
    if len(found) == 2 and ("–" in t or "-" in t or " to " in t):
        a, b = STAGES.index(found[0]), STAGES.index(found[1])
        return STAGES[min(a, b): max(a, b) + 1]
    return found


def parse_scenes(md: str):
    """Parse the video simulation section into scenes, lines and pause points."""
    title_m = re.search(r'Video simulation:\s*["“](.+?)["”]\s*$', md.splitlines()[0] if md else "")
    video = {"title": clean(title_m.group(1)) if title_m else "Video simulation",
             "purpose": "", "production": "", "scenes": [], "using": "", "notes": []}
    blocks = re.split(r"\n\s*\n", md)
    scene = None
    for b in blocks:
        s = b.strip()
        if not s or s.startswith("## "):
            continue
        m = re.match(r"\*\*Purpose\.\*\*\s*(.*)", s, re.S)
        if m:
            video["purpose"] = clean(m.group(1)); continue
        m = re.match(r"\*\*Production notes\.\*\*\s*(.*)", s, re.S)
        if m:
            video["production"] = clean(m.group(1)); continue
        m = re.match(r"\*\*Scene (\d+):\s*(.+?)\*\*\s*(.*)", s, re.S)
        if m:
            head = clean(m.group(2)).rstrip(".")
            dur = re.search(r"\(([^)]*min[^)]*)\)", head)
            title = re.sub(r"\s*\([^)]*\)\s*$", "", head).strip()
            scene = {"n": int(m.group(1)), "title": title,
                     "duration": dur.group(1) if dur else "",
                     "narration": clean(m.group(3)), "lines": [], "pauses": []}
            video["scenes"].append(scene)
            continue
        if s.startswith(">"):
            body = "\n".join(l.lstrip(">").strip() for l in s.splitlines())
            if re.match(r"\*\*(Facilitator|Course) note", body):
                video["notes"].append(clean(body)); continue
            if scene is None:
                continue
            for para in re.split(r"\n\s*\n", body):
                p = para.strip()
                if not p:
                    continue
                m = re.match(r"\*\*(.+?):\*\*\s*(.*)", p, re.S)
                if m:
                    scene["lines"].append({"who": clean(m.group(1)), "text": clean(m.group(2))})
                else:
                    scene["lines"].append({"who": "", "text": clean(p)})
            continue
        m = re.match(r"\*\*⏸\s*Pause point (\d+)\.\*\*\s*(.*)", s, re.S)
        if m:
            target = scene if scene else {"pauses": []}
            target["pauses"].append({"n": int(m.group(1)), "question": clean(m.group(2)), "model": ""})
            continue
        m = re.match(r"\*Model response:\*\s*(.*)", s, re.S)
        if m and scene and scene["pauses"]:
            scene["pauses"][-1]["model"] = clean(m.group(1)); continue
        m = re.match(r"\*\*Using the video[^*]*\*\*\s*(.*)", s, re.S)
        if m:
            video["using"] = clean(m.group(1)); continue
        if scene is not None and not scene["lines"] and not scene["pauses"]:
            scene["narration"] = (scene["narration"] + " " + clean(s)).strip()
        elif scene is not None:
            scene["lines"].append({"who": "", "text": clean(s)})
    return video


def parse_module(dom: int, num: int, title: str, body: str):
    mid = f"{PREFIX}{dom}.{num}"
    secs = {}
    parts = list(SECTION_RE.finditer(body))
    for i, m in enumerate(parts):
        end = parts[i + 1].start() if i + 1 < len(parts) else len(body)
        secs[int(m.group(1))] = {"heading": clean(m.group(2)), "md": body[m.end():end].strip()}

    mod = {"id": mid, "domain": dom, "num": num, "title": clean(title),
           "sections": {str(k): v for k, v in secs.items()}}

    # 1. Standard
    s1 = secs.get(1, {}).get("md", "")
    m = re.search(r"\*\*Domain[^*]*?Sub-theme[^:]*:\s*(.+?)\*\*", s1)
    mod["subtheme"] = clean(m.group(1)) if m else ""
    m = re.search(r"\*\*Standard\s+[\d.]+[^*]*\*\*", s1)
    mod["standard"] = clean(m.group(0)) if m else ""
    mod["expectations"] = {}
    for _, header, rows in tables(s1):
        if header and "stage" in header[0].lower():
            for r in rows:
                if len(r) >= 2:
                    for st in stage_of(r[0]):
                        mod["expectations"][st] = clean(r[1])
            break
    mod["notes"] = [clean(n) for n in re.findall(r"^>\s*(\*\*(?:Course|Facilitator) note.*?)$", body, re.M)]

    # 2. Outcomes
    mod["outcomes"] = {}
    for _, header, rows in tables(secs.get(2, {}).get("md", "")):
        for r in rows:
            if len(r) >= 2:
                for st in stage_of(r[0]):
                    mod["outcomes"].setdefault(st, clean(r[1]))
        break

    # 5. Activities (two layouts: Code|Stage|Activity|Time, or ### Stage + Code|Activity|Type|Time)
    acts = []
    for heading, header, rows in tables(secs.get(5, {}).get("md", "")):
        h = [c.lower() for c in header]
        for r in rows:
            row = dict(zip(h, r))
            stage = row.get("stage") or heading
            st = stage_of(stage)
            text = row.get("activity", "")
            nm = re.match(r"\*\*(.+?)\*\*\s*(.*)", text, re.S)
            acts.append({
                "code": clean(row.get("code", "")),
                "stage": st[0] if st else "",
                "name": clean(nm.group(1)).rstrip(".") if nm else "",
                "task": clean(nm.group(2)) if nm else clean(text),
                "type": clean(row.get("type", "")),
                "time": clean(row.get("time", "")),
            })
    mod["activities"] = acts

    # 4. Examples
    ex = []
    for m in re.finditer(r"\*\*Example ([A-Z]):\s*(.+?)\*\*\s*(.+?)(?=\n\s*\n|\Z)", secs.get(4, {}).get("md", ""), re.S):
        head = clean(m.group(2)).rstrip(".")
        st = re.search(r"\((Beginner|Proficient|Mentor|Distinguished)\)", head)
        ex.append({"letter": m.group(1), "title": re.sub(r"\s*\((Beginner|Proficient|Mentor|Distinguished)\)", "", head),
                   "stage": st.group(1) if st else "", "text": clean(m.group(3))})
    mod["examples"] = ex

    # 6. Video
    mod["video"] = parse_scenes("## 6. " + secs[6]["heading"] + "\n\n" + secs[6]["md"]) if 6 in secs else None

    # 7. Evidence
    ev = []
    for _, header, rows in tables(secs.get(7, {}).get("md", "")):
        h = [c.lower() for c in header]
        for r in rows:
            row = dict(zip(h, r))
            vals = list(row.values())
            ev.append({"stage": clean(vals[0]) if vals else "",
                       "element": clean(vals[1]) if len(vals) > 1 else "",
                       "activities": clean(vals[2]) if len(vals) > 2 else "",
                       "evidence": clean(vals[3]) if len(vals) > 3 else "",
                       "why": clean(vals[4]) if len(vals) > 4 else ""})
        break
    mod["evidence"] = ev

    # 8. Quiz + glossary
    quiz, gloss = [], []
    for _, header, rows in tables(secs.get(8, {}).get("md", "")):
        h = [c.lower() for c in header]
        if "question" in h:
            qi, ai = h.index("question"), h.index("answer") if "answer" in h else len(h) - 1
            for r in rows:
                if len(r) > max(qi, ai):
                    quiz.append({"q": clean(r[qi]), "a": clean(r[ai])})
        elif h and h[0] == "english":
            for r in rows:
                if len(r) >= 4:
                    gloss.append({"en": clean(r[0]), "ha": clean(r[1]), "yo": clean(r[2]), "ig": clean(r[3])})
    mod["quiz"] = quiz
    mod["glossary"] = gloss
    return mod


def split_overview(text: str):
    """Text before the first module in a domain file is the course overview."""
    m = MODULE_RE.search(text)
    return (text[: m.start()] if m else text).strip()


def main():
    files = sorted(RAW.glob("*.md"))
    if not files:
        sys.exit(f"No Markdown files in {RAW}")
    modules, overviews = {}, {}
    for f in files:
        text = f.read_text(encoding="utf-8")
        ov = split_overview(text)
        dm = re.search(r"Domain\s+(\d)", ov[:400])
        if ov and dm and "Course overview" in ov:
            overviews[int(dm.group(1))] = ov
        ms = list(MODULE_RE.finditer(text))
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
            dom, num = int(m.group(1)), int(m.group(2))
            body = text[m.end():end]
            # trim any following tab's overview that was concatenated after the last module
            nxt = re.search(r"^# (?!Module)", body, re.M)
            if nxt:
                body = body[: nxt.start()]
            modules[f"{PREFIX}{dom}.{num}"] = parse_module(dom, num, m.group(3), body)

    ordered = sorted(modules.values(), key=lambda x: (x["domain"], x["num"]))
    domains = []
    for d in sorted({m["domain"] for m in ordered}):
        mods = [m for m in ordered if m["domain"] == d]
        subthemes = []
        for m in mods:
            if m["subtheme"] and m["subtheme"] not in subthemes:
                subthemes.append(m["subtheme"])
        domains.append({"n": d, "name": DOMAIN_NAMES.get(d, f"Domain {d}"),
                        "overview": overviews.get(d, ""), "subthemes": subthemes,
                        "modules": [{"id": m["id"], "title": m["title"], "subtheme": m["subtheme"]} for m in mods]})

    course = {"title": "TRCN School Leadership Standards CPD" if LEADERSHIP else "TRCN Professional Standards CPD",
              "track": "leadership" if LEADERSHIP else "teaching", "edition": "2026",
              "domains": domains, "modules": {m["id"]: m for m in ordered}}
    (OUT / ("leadership.json" if LEADERSHIP else "modules.json")).write_text(json.dumps(course, ensure_ascii=False), encoding="utf-8")

    demo = dict(course)
    demo["modules"] = {k: v for k, v in course["modules"].items() if k in DEMO_MODULES}
    demo["demo"] = True
    (OUT / ("leadership-demo.json" if LEADERSHIP else "demo.json")).write_text(json.dumps(demo, ensure_ascii=False), encoding="utf-8")

    # Report
    print(f"Parsed {len(ordered)} modules across {len(domains)} domains")
    for m in ordered:
        v = m["video"] or {"scenes": []}
        pauses = sum(len(s["pauses"]) for s in v["scenes"])
        flags = []
        if len(m["expectations"]) < 4: flags.append(f"exp={len(m['expectations'])}")
        if not m["activities"]: flags.append("no-activities")
        if not v["scenes"]: flags.append("no-scenes")
        if not m["quiz"]: flags.append("no-quiz")
        if not m["glossary"]: flags.append("no-glossary")
        print(f"  {m['id']:>5} {m['title'][:48]:48} acts={len(m['activities']):2} scenes={len(v['scenes'])} pauses={pauses} quiz={len(m['quiz'])} {' '.join(flags)}")


if __name__ == "__main__":
    main()
