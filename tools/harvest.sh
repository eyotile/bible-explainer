#!/usr/bin/env bash
# Root session: take in one finished sub-session in one command.
#   bash tools/harvest.sh <project>            e.g. bash tools/harvest.sh x16-good-samaritan
# Fetches claude/<project>, copies the post to OUT (default /tmp/harvest/<project>), makes an 8 s contact sheet,
# prints the session's lessons, then merges the branch into main. It does not push and does not edit LESSONS.md:
# read the sheet and the lessons, then append them under the right batch in video-studio/LESSONS.md.
set -e
P="$1"; [ -n "$P" ] || { echo "usage: harvest.sh <project>"; exit 1; }
REPO="$(cd "$(dirname "$0")/.." && pwd)"; cd "$REPO"
B="claude/$P"; OUT="${OUT:-/tmp/harvest}/$P"; mkdir -p "$OUT"
git fetch -q origin "$B"
POST=$(git ls-tree -r --name-only "origin/$B" -- "video-studio/projects/$P" | grep -E '_post\.mp4$' | grep -v draft | tail -1)
if [ -n "$POST" ]; then
  git show "origin/$B:$POST" > "$OUT/$(basename "$POST")"
  ffmpeg -v error -y -i "$OUT/$(basename "$POST")" -vf "fps=1/8,scale=216:-1,tile=6x2" -frames:v 1 "$OUT/sheet.jpg"
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$(basename "$POST")")
  echo "post:  $OUT/$(basename "$POST")  (${D%.*} s, $(du -m "$OUT/$(basename "$POST")" | cut -f1) MB)"
  echo "sheet: $OUT/sheet.jpg"
else
  echo "no _post.mp4 on $B"
fi
echo "--- lessons ---"
git show "origin/$B:video-studio/projects/$P/work/SESSION_LOG.md" 2>/dev/null | awk '/^## .*[Ll]esson/{f=1;next} /^## /{f=0} f' | sed '/^$/d'
echo "--- merge ---"
git merge -q --no-edit "origin/$B" && echo "merged $B into $(git branch --show-current)" || { echo "CONFLICT: both sides usually only add; keep both, then git add + git commit --no-edit"; git diff --name-only --diff-filter=U; }
