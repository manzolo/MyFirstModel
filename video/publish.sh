#!/usr/bin/env bash
# Puts video/*.mp4 on the media branch, as its only commit. Nothing in the working tree is touched.
set -euo pipefail
cd "$(dirname "$0")/.."

for subtitles in video/*.it.vtt; do
    test -s "${subtitles%.it.vtt}.mp4" || { echo "no video for $subtitles" >&2; exit 1; }
done

index=$(mktemp -u)
trap 'rm -f "$index"' EXIT
export GIT_INDEX_FILE=$index
note=$(printf '%s\n' '# Videos of the lessons' '' \
    'Only the videos live here; everything else is on `main`. The voice comes from XTTS-v2: **non-commercial use only** (see `LICENSE` on `main`).' \
    | git hash-object -w --stdin)
git update-index --add --cacheinfo "100644,$note,README.md"
git add -f video/*.mp4
tree=$(git write-tree)
commit=$(git commit-tree "$tree" -m "Videos of the lessons ($(git rev-parse --short main))")
git push --force origin "$commit:refs/heads/media"
