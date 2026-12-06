#!/usr/bin/env python3
"""Build content/programmes.json: the TRCN MCPD programme catalogue.

Each programme is a unit TRCN approves and credits: one per domain for the Teaching and
Leadership courses, and one per strand for SKE. Contact hours are estimated from the content:
  standards modules: 1.5 h of learning content + the Beginner-stage activity times
  SKE: about 220 study hours (from the SKE course framework)
Credit values are NOT set here. TRCN assigns them on approval; the admin page records the
official value. The estimate shown before approval comes from the rules in the Worker.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READING_HOURS = 1.5


def hours(t):
    t = (t or "").lower()
    m = re.search(r"(\d+(?:\.\d+)?)\s*(h|min)", t)
    if not m:
        return 0.0
    v = float(m.group(1))
    return v / 60 if m.group(2) == "min" else v


def module_hours(m):
    acts = [a for a in m.get("activities", []) if a.get("stage") == "Beginner"]
    return READING_HOURS + sum(hours(a.get("time")) for a in acts)


REQS = {}  # module id -> what "done" means, mirrored from assets/js/store.js status()


def standards(path, course, prefix, label):
    d = json.loads((ROOT / "content" / path).read_text(encoding="utf-8"))
    for mid, m in d["modules"].items():
        REQS[mid] = {"acts": [[a["code"], a["stage"]] for a in m.get("activities", [])], "quiz": len(m.get("quiz", []))}
    out = []
    for dom in d["domains"]:
        ids = [m["id"] for m in dom["modules"] if m["id"] in d["modules"]]
        h = sum(module_hours(d["modules"][i]) for i in ids)
        out.append({
            "id": f"{prefix}-D{dom['n']}",
            "course": course,
            "title": f"{label} Domain {dom['n']}: {dom['name']}",
            "modules": ids,
            "contactHours": round(h),
            "category": "SHORT_TERM",
            "deliveryMode": "SELF_PACED",
            "needsSignoff": False,
        })
    return out


def ske():
    d = json.loads((ROOT / "content" / "ske.json").read_text(encoding="utf-8"))
    parts = d["order"]
    strands = [("A", "Mathematics (Numeracy)"), ("B", "Literacy (English)"), ("C", "Digital Literacy (Computing)")]
    return [{
        "id": f"SKE-{code}",
        "course": "ske",
        "title": f"Subject Knowledge Enhancement: {name}",
        "modules": parts,
        "contactHours": 220,
        "category": "MEDIUM_TERM",
        "deliveryMode": "SELF_PACED",
        "needsSignoff": True,
    } for code, name in strands]


def main():
    progs = (standards("modules.json", "teaching", "T", "Teaching Standards")
             + standards("leadership.json", "leadership", "L", "School Leadership Standards")
             + ske())
    out = {"edition": "2026", "programmes": progs, "requirements": REQS}
    (ROOT / "content" / "programmes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for p in progs:
        print(f"{p['id']:<8} {len(p['modules']):>3} parts {p['contactHours']:>4} h  {p['title']}")


if __name__ == "__main__":
    main()
