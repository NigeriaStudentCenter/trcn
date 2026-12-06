#!/usr/bin/env python3
"""Build content/ske.json (and ske-demo.json) from content/raw-ske/*.md.

The SKE course is session-based, not standard-based, so each Markdown file becomes
one "part" shown as a page. Parts are grouped for the course map.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "content" / "raw-ske"

SESSION_ORDER = []
for n in range(1, 12):
    SESSION_ORDER.append(f"session-{n:02d}")
    if n in (3, 6, 9):
        SESSION_ORDER.append(f"checkpoint-{n // 3}")

GROUPS = [
    ("start", "Start here", "🧭", ["00-overview", "01-tutor-handbook", "02-trcn-application"]),
    ("audits", "Subject Knowledge Audits", "📝", ["audit-maths", "audit-literacy", "audit-digital"]),
    ("sessions", "Sessions and checkpoints", "📚", SESSION_ORDER),
    ("practice", "Practice and assignments", "✍️", ["practice-sets", "assignments"]),
    ("safeguarding", "Safeguarding", "🛡️", ["safeguarding-draft"]),
]
DEMO = ["00-overview", "audit-maths", "session-01", "checkpoint-1", "safeguarding-draft"]
SUBJECTS = {"Maths": r"\bmath|numeracy|fraction|number", "Literacy": r"\bliteracy|reading|phonics|writing",
            "Digital": r"\bdigital|ict|spreadsheet|online|computer", "Safeguarding": r"safeguard|\bDSL\b|child protection"}


def part(slug):
    f = RAW / f"{slug}.md"
    if not f.exists():
        return None
    text = f.read_text(encoding="utf-8").strip()
    m = re.match(r"#\s+(.+)\n", text)
    title = m.group(1).strip() if m else slug.replace("-", " ").title()
    body = text[m.end():] if m else text
    blurb = ""
    for para in re.split(r"\n\s*\n", body):
        p = para.strip()
        if p and not p.startswith(("#", "|", "-", "*", "```", ">", "<")):
            blurb = re.sub(r"[*_`\[\]]", "", p)
            break
    if len(blurb) > 220:
        blurb = blurb[:217].rsplit(" ", 1)[0] + "…"
    head = body[:6000]
    subjects = [k for k, rx in SUBJECTS.items() if len(re.findall(rx, head, re.I)) >= 2]
    return {"id": slug, "title": title, "blurb": blurb, "subjects": subjects, "md": body,
            "howtos": body.count("```howto"), "startHere": "Start here" in body}


def build(only=None):
    groups, parts = [], {}
    for gid, name, icon, slugs in GROUPS:
        items = []
        for s in slugs:
            if only and s not in only:
                continue
            p = part(s)
            if not p:
                continue
            p["group"] = gid
            parts[s] = p
            items.append({k: p[k] for k in ("id", "title", "blurb", "subjects", "howtos")})
        if items:
            groups.append({"id": gid, "name": name, "icon": icon, "items": items})
    order = [i["id"] for g in groups for i in g["items"]]
    return {"title": "Subject Knowledge Enhancement (SKE)", "track": "ske", "edition": "2026",
            "demo": bool(only), "groups": groups, "order": order, "parts": parts}


def main():
    full = build()
    (ROOT / "content" / "ske.json").write_text(json.dumps(full, ensure_ascii=False), encoding="utf-8")
    (ROOT / "content" / "ske-demo.json").write_text(json.dumps(build(set(DEMO)), ensure_ascii=False), encoding="utf-8")
    for g in full["groups"]:
        print(f"{g['name']}:")
        for i in g["items"]:
            print(f"   {i['id']:<22} {i['title'][:60]:<60} howtos={i['howtos']} {','.join(i['subjects'])}")
    print(f"{len(full['parts'])} parts")


if __name__ == "__main__":
    main()
