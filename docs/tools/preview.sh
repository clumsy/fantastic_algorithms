#!/bin/sh
# Screenshot a page (or every figure in a post) with headless Chrome.
# usage: tools/preview.sh <file.html | post-dir> <out.png> [height]
set -e
target=$1; out=$2; h=${3:-3000}
rm -f "$out"
if [ -d "$target" ]; then
  page=$(mktemp -t figs).html
  { echo '<body style="width:860px">'; for f in "$target"/img/*.svg; do echo "<p>$f</p><img src=\"file://$(cd "$(dirname "$f")" && pwd)/$(basename "$f")\" style=\"max-width:860px;border:1px solid #eee\">"; done; } > "$page"
  target=$page
fi
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --allow-file-access-from-files --virtual-time-budget=8000 --window-size=900,"$h" --screenshot="$out" "file://$(cd "$(dirname "$target")" && pwd)/$(basename "$target")" >/tmp/preview-chrome.log 2>&1
# Chrome can return before the PNG lands; wait for it.
for _ in $(seq 30); do [ -s "$out" ] && exit 0; sleep 0.5; done
echo "no screenshot written; see /tmp/preview-chrome.log" >&2; exit 1
