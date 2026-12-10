#!/usr/bin/env bash
# Build the demo site (trcn.bsoedu.org) into dist-demo/ from the full site.
set -euo pipefail
cd "$(dirname "$0")/.."
if ls content/raw/*.md >/dev/null 2>&1; then python3 tools/build_content.py >/dev/null; [ -d content/raw-leadership ] && python3 tools/build_content.py --leadership >/dev/null; else echo "No course content yet: demo will show the coming-soon page"; fi
rm -rf dist-demo && mkdir -p dist-demo/content
python3 tools/build_templates.py >/dev/null
cp -r index.html voices.html assets sw.js manifest.webmanifest dist-demo/
sed -i "s/\"short_name\": \"TRCN CPD\"/\"short_name\": \"TRCN Demo\"/" dist-demo/manifest.webmanifest
[ -f content/demo.json ] && cp content/demo.json dist-demo/content/demo.json || true
python3 tools/build_ske.py >/dev/null
python3 tools/build_programmes.py >/dev/null
[ -f content/ske-demo.json ] && cp content/ske-demo.json dist-demo/content/ske-demo.json || true
[ -f content/leadership-demo.json ] && cp content/leadership-demo.json dist-demo/content/leadership-demo.json || true
# Translations for the demo's modules and SKE parts only
python3 - <<'PY'
import json, pathlib, shutil
ids = {"teaching": json.load(open("content/demo.json"))["modules"].keys(),
       "leadership": json.load(open("content/leadership-demo.json"))["modules"].keys(),
       "ske": json.load(open("content/ske-demo.json"))["parts"].keys()}
for lang in ("ha", "yo", "ig"):
    for course, keep in ids.items():
        for i in keep:
            f = pathlib.Path(f"content/i18n/{lang}/{course}/{i}.json")
            if f.exists():
                out = pathlib.Path("dist-demo") / f; out.parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, out)
PY
cat > dist-demo/config.js <<'CFG'
window.TRCN_CONFIG = {
  site: "demo",
  dataUrl: "content/demo.json",
  leadershipUrl: "content/leadership-demo.json",
  skeUrl: "content/ske-demo.json",
  lms: false,
  fullCourseUrl: "https://teachercpd.bsoedu.org",
  demoUrl: "https://trcn.bsoedu.org",
  aiEndpoint: "",
  naturalVoices: NATURAL_VOICES
};
CFG
# keep the same AI endpoint as the full site
EP=$(sed -n 's/.*aiEndpoint: *"\([^"]*\)".*/\1/p' config.js)
sed -i "s#aiEndpoint: \"\"#aiEndpoint: \"$EP\"#" dist-demo/config.js
# and the same simulation voices
NV=$(sed -n 's/.*naturalVoices: *\({[^}]*}\).*/\1/p' config.js)
sed -i "s#NATURAL_VOICES#${NV:-{\}}#" dist-demo/config.js
echo "trcn.bsoedu.org" > dist-demo/CNAME
touch dist-demo/.nojekyll
cp tools/demo-README.md dist-demo/README.md
echo "Demo built in dist-demo/ ($(du -sh dist-demo | cut -f1))"
