#!/usr/bin/env python3
"""Course translation helper.

  python3 tools/i18n.py extract      write content/i18n/src/<course>/<id>.json: {"path": "English text"}
  python3 tools/i18n.py check        validate content/i18n/<lang>/<course>/<id>.json against the source
  python3 tools/i18n.py status       how much is translated, per course and language

Only learner-visible text is extracted. Names used by the 3D classroom ("who"), codes, stages, ids,
numbers and the glossary (already trilingual) are left out, so translations can never break them.
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
I18N = ROOT / "content/i18n"
LANGS = ["ha", "yo", "ig"]
COURSES = {"teaching": "content/modules.json", "leadership": "content/leadership.json", "ske": "content/ske.json"}
SKIP = {"id", "domain", "num", "code", "stage", "letter", "n", "who", "glossary", "duration", "time", "group",
        "subjects", "howtos", "startHere", "blurb", "production", "sections"}

def module_strings(m):
    out = {}
    def walk(o, p):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in SKIP: continue
                walk(v, f"{p}.{k}" if p else k)
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{p}.{i}")
        elif isinstance(o, str) and re.search(r"[A-Za-z]{2}", o):
            out[p] = o
    walk(m, "")
    # Section text that is actually shown on the page (see app.js): headings, and markdown for 1, 3, 4,
    # plus 5 and 7 only when the module has no structured activities/evidence.
    for k, s in (m.get("sections") or {}).items():
        out[f"sections.{k}.heading"] = s["heading"]
        if k in ("1", "3", "4") or (k == "5" and not m.get("activities")) or (k == "7" and not m.get("evidence")):
            out[f"sections.{k}.md"] = s["md"]
    return out

def split_long(strings, limit=1100):
    """Split very long markdown into pieces at headings or paragraph breaks, keys "<path>~0", "~1" …
    The site joins the pieces back in order, so the split points never show."""
    out = {}
    for k, v in strings.items():
        if words(v) <= limit: out[k] = v; continue
        cuts = [m.start() for m in re.finditer(r"\n(?=#{2,4} )", v)]
        paras = [m.start() for m in re.finditer(r"\n\n(?=[^|\n])", v)]
        pieces, start, cur = [], 0, 0
        for pos in sorted(set(cuts + paras)):
            if words(v[start:pos]) >= limit or (pos in cuts and words(v[start:pos]) >= limit * 0.6):
                pieces.append(v[start:pos]); start = pos
        pieces.append(v[start:])
        for i, piece in enumerate(pieces): out[f"{k}~{i}"] = piece
    return out

def items(course):
    d = json.load(open(ROOT / COURSES[course]))
    if course == "ske":
        for pid, p in d["parts"].items():
            yield pid, split_long({k: p[k] for k in ("title", "md") if p.get(k)})
    else:
        for mid, m in d["modules"].items():
            yield mid, split_long(module_strings(m))

def words(s): return len(re.findall(r"\w+", s))

def extract():
    tot = 0
    for c in COURSES:
        for i, strings in items(c):
            f = I18N / "src" / c / f"{i}.json"; f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(strings, ensure_ascii=False, indent=1))
            tot += sum(words(v) for v in strings.values())
    print("source words:", tot)

def check(verbose=True):
    bad = 0
    for lang in LANGS:
        for f in sorted((I18N / lang).glob("*/*.json")) if (I18N / lang).exists() else []:
            src = json.loads((I18N / "src" / f.parent.name / f.name).read_text())
            try: tr = json.loads(f.read_text())
            except Exception as e: print("BAD JSON", f, e); bad += 1; continue
            strings = tr.get("strings", tr)
            missing = [k for k in src if k not in strings]
            extra = [k for k in strings if k not in src]
            tables = [k for k in src if k in strings and src[k].count("\n|") != strings[k].count("\n|")]
            edge = lambda t: (len(t) - len(t.lstrip("\n")), len(t) - len(t.rstrip("\n")))
            tables += [k + " (line breaks at start/end)" for k in src if k in strings and "~" in k and edge(src[k]) != edge(strings[k])]
            if missing or extra or tables:
                bad += 1
                if verbose: print(f"{f.relative_to(I18N)}: missing {len(missing)} {missing[:3]} extra {len(extra)} table-rows {tables[:3]}")
    print("files with problems:", bad); return bad

def merge(lang, course, item):
    """Join the part files a translator wrote (tmp/<lang>/<course>/<id>/*.json) into one translation file."""
    parts = sorted((I18N / "tmp" / lang / course / item).glob("*.json"))
    strings = {}
    for p in parts: strings.update(json.loads(p.read_text()))
    src = json.loads((I18N / "src" / course / f"{item}.json").read_text())
    missing = [k for k in src if k not in strings]
    out = I18N / lang / course / f"{item}.json"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"lang": lang, "course": course, "id": item, "status": "draft",
                               "strings": {k: strings[k] for k in src if k in strings}}, ensure_ascii=False, separators=(",", ":")))
    print(f"{out.relative_to(I18N)}: {len(strings)} of {len(src)} strings", f"MISSING {missing[:5]}" if missing else "complete")

def todo(lang, course, item):
    """Print the keys still to translate, with their word counts, to help split the work into parts."""
    src = json.loads((I18N / "src" / course / f"{item}.json").read_text())
    done = {}
    for p in (I18N / "tmp" / lang / course / item).glob("*.json"): done.update(json.loads(p.read_text()))
    for k, v in src.items():
        if k not in done: print(words(v), k)

def status():
    for c in COURSES:
        ids = [p.stem for p in (I18N / "src" / c).glob("*.json")]
        print(c, len(ids), "items:", ", ".join(f"{l} {len(list((I18N / l / c).glob('*.json')))}" for l in LANGS))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd in ("merge", "todo"): {"merge": merge, "todo": todo}[cmd](*sys.argv[2:5])
    else: {"extract": extract, "check": check, "status": status}[cmd]()
