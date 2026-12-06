#!/usr/bin/env python3
"""Build content/programmes.json: the TRCN MCPD programme catalogue.

TRCN formula (Professional Standards for Nigerian Teachers, s.7.4): "The credit units are defined as the
number of hours spent on qualitative training", e.g. a 4-day workshop x 7 hours = 28 credit units.
So 1 credit unit = 1 hour of training. Training hours for each module are worked out from its content:
  study time   = words of learning content / STUDY_WPM
  video time   = stated video minutes x 2 (watching + pause-point discussion)
  check time   = QUIZ_MIN per knowledge-check question
  activities   = stated times of the activities required at the learner's stage (stages are cumulative)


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
STUDY_WPM = 100      # careful study pace with note-taking and worked examples
QUIZ_MIN = 3         # minutes per knowledge-check question
STAGES = ["Beginner", "Proficient", "Mentor", "Distinguished"]


def hours(t):
    t = (t or "").lower()
    m = re.search(r"(\d+(?:\.\d+)?)\s*(h|min)", t)
    if not m:
        return 0.0
    v = float(m.group(1))
    return v / 60 if m.group(2) == "min" else v


def words(x):
    return len(re.findall(r"[A-Za-z\u00C0-\u024F']+", json.dumps(x, ensure_ascii=False)))


def module_hours(m):
    """Training hours for one module, per stage, split into components."""
    study = words(m.get("sections", {})) / STUDY_WPM / 60
    vm = re.search(r"(\d+)\s*minutes", (m.get("video") or {}).get("production", ""))
    video = (int(vm.group(1)) * 2 / 60) if vm else 0
    check = len(m.get("quiz", [])) * QUIZ_MIN / 60
    out = {}
    for i, st in enumerate(STAGES):
        acts = sum(hours(a.get("time")) for a in m.get("activities", []) if a.get("stage") in STAGES[:i + 1])
        out[st] = {"study": study, "video": video, "check": check, "activities": acts}
    return out


def add(total, part):
    for st in STAGES:
        for k, v in part[st].items():
            total.setdefault(st, {}).setdefault(k, 0)
            total[st][k] += v


REQS = {}  # module id -> what "done" means, mirrored from assets/js/store.js status()
QUIZ = {}  # module id -> [{q, a}] knowledge-check items: the bank for the final assessment


def standards(path, course, prefix, label):
    d = json.loads((ROOT / "content" / path).read_text(encoding="utf-8"))
    for mid, m in d["modules"].items():
        REQS[mid] = {"acts": [[a["code"], a["stage"]] for a in m.get("activities", [])], "quiz": len(m.get("quiz", []))}
        QUIZ[mid] = [{"q": x["q"], "a": x["a"]} for x in m.get("quiz", [])]
    out = []
    for dom in d["domains"]:
        ids = [m["id"] for m in dom["modules"] if m["id"] in d["modules"]]
        tot = {}
        for i in ids:
            add(tot, module_hours(d["modules"][i]))
        by_stage = {st: {**{k: round(v, 1) for k, v in tot[st].items()}, "total": int(sum(tot[st].values()))} for st in STAGES}
        out.append({
            "id": f"{prefix}-D{dom['n']}",
            "course": course,
            "title": f"{label} Domain {dom['n']}: {dom['name']}",
            "modules": ids,
            "contactHours": by_stage["Beginner"]["total"],
            "hoursByStage": by_stage,
            "category": "SHORT_TERM",
            "deliveryMode": "SELF_PACED",
            "needsSignoff": False,
            "finalAssessment": True,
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
        "contactHours": 220,   # SKE framework: 11 sessions x about 20 study hours
        "hoursByStage": None,
        "category": "MEDIUM_TERM",
        "deliveryMode": "SELF_PACED",
        "needsSignoff": True,
        "finalAssessment": False,   # SKE uses its three checkpoints and tutor sign-off instead
    } for code, name in strands]


def main():
    progs = (standards("modules.json", "teaching", "T", "Teaching Standards")
             + standards("leadership.json", "leadership", "L", "School Leadership Standards")
             + ske())
    banks = {p["id"]: [{"m": mid, "i": i, **qa} for mid in p["modules"] for i, qa in enumerate(QUIZ.get(mid, []))] for p in progs if p.get("finalAssessment")}
    out = {"edition": "2026", "programmes": progs, "requirements": REQS, "assessmentBanks": banks,
           "completionRules": {"source": "TRCN MCPD portal (mcpd.trcn.gov.ng), accredited provider course rules, 2026",
                               "moduleAssessmentPass": 70, "finalAssessmentQuestions": 30, "finalAssessmentPass": 70,
                               "reflectionJournalMinWords": 250, "evaluationSurvey": True},
           "formula": {"source": "TRCN, Professional Standards for Nigerian Teachers, section 7.4",
                       "rule": "1 PCU credit point = 1 hour of qualitative training (TRCN: 4 days x 7 hours = 28 credit units; TRCN MCPD portal: 10 hours of content = 10 PCU)",
                       "studyWordsPerMinute": STUDY_WPM, "quizMinutesPerQuestion": QUIZ_MIN, "videoFactor": 2},
           "mcpdRequirement": {"source": "TRCN, Professional Standards for Nigerian Teachers, Table 1 (last minimum TRCN has published); licences are renewed every 3 years on evidence of MCPD (TRCN Registrar, Nov 2026)", "periodYears": 3, "minimum": 130,
                               "categories": [
                                   {"id": "TRCN_WORKSHOPS", "name": "TRCN capacity building: Workshops & Roundtables", "Primary": 50, "Secondary": 50, "Tertiary": 30},
                                   {"id": "ANNUAL_CONFERENCE", "name": "Annual Conference of Registered Teachers", "Primary": 30, "Secondary": 30, "Tertiary": 50},
                                   {"id": "STAKEHOLDER", "name": "Approved Stakeholders' Seminars & Workshops", "Primary": 50, "Secondary": 50, "Tertiary": 50}]}}
    (ROOT / "content" / "programmes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for p in progs:
        hs = p.get("hoursByStage")
        stages = " / ".join(str(hs[st]["total"]) for st in STAGES) if hs else "220"
        print(f"{p['id']:<8} {len(p['modules']):>3} parts  credits B/P/M/D: {stages:<20} {p['title'][:50]}")
        if hs:
            b = hs["Beginner"]; print(f"          Beginner: study {b['study']} h, video {b['video']} h, checks {b['check']} h, activities {b['activities']} h")


if __name__ == "__main__":
    main()
