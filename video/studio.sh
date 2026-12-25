#!/usr/bin/env bash
# Put a clean clone of the last commit in the recording VM and serve it there.
# Usage: eval "$(mbot studio env)"; video/studio.sh
set -euo pipefail
: "${TOUR_VM:?eval \"\$(mbot studio env)\" first}"
root="$(cd "$(dirname "$0")/.." && pwd)"
bundle="$(mktemp --suffix=.bundle)"
trap 'rm -f "$bundle"' EXIT
git -C "$root" bundle create -q "$bundle" HEAD main
scp -q "$bundle" "$TOUR_VM:/tmp/mfm.bundle"
ssh -n "$TOUR_VM" 'rm -rf ~/lab/demo/MyFirstModel && git clone -q -b main /tmp/mfm.bundle ~/lab/demo/MyFirstModel && rm /tmp/mfm.bundle'
# Chromium in the VM offers to translate Italian pages: only there, tell it not to
ssh -n "$TOUR_VM" "sed -i 's|<html lang=\"it\">|<html lang=\"it\" translate=\"no\">|; s|<head>|<head><meta name=\"google\" content=\"notranslate\">|' ~/lab/demo/MyFirstModel/index.html"
ssh -n "$TOUR_VM" 'pkill -f "tools/serve.p[y]" || true'
ssh -n "$TOUR_VM" 'cd ~/lab/demo/MyFirstModel && setsid -f python3 tools/serve.py 8000 >/tmp/mfm.log 2>&1 </dev/null; sleep 1; curl -fsI http://127.0.0.1:8000/ | head -1; git log --oneline -1'
