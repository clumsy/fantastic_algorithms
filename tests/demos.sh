#!/bin/sh
# Run each post's demo in headless Chrome and print what it shows, to catch
# page errors and wrong output that the core tests in run.js cannot see.
# Each line of tests/demos.txt is "post|javascript that pushes results onto R".
# usage: tests/demos.sh [post ...]      CHROME=/path/to/chrome to override
set -e
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
[ -x "$CHROME" ] || CHROME=$(command -v google-chrome || command -v chromium || true)
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME" >&2; exit 1; }
fails=0
t=
trap 'rm -f "$t"' EXIT INT TERM     # never leave a temporary page behind; only its own, as several of these may run side by side
while IFS='|' read -r post js; do
  [ -n "$post" ] || continue
  if [ $# -gt 0 ]; then case " $* " in *" $post "*) ;; *) continue ;; esac; fi
  t="docs/$post/__demo.html"
  cp "docs/$post/index.html" "$t"
  printf '%s\n' "<script>window.addEventListener('error',e=>{window.__err=(window.__err||'')+e.message});window.addEventListener('load',()=>setTimeout(()=>{let R=[];try{ $js }catch(e){R.push('ERROR '+e)}; if(window.__err) R.push('PAGE ERROR '+window.__err); let d=document.createElement('pre');d.id='__out';d.textContent=R.join('\n---\n');document.body.appendChild(d);},1000));</script>" >> "$t"
  out=$("$CHROME" --headless=new --disable-gpu --virtual-time-budget=20000 --timeout=60000 --dump-dom "file://$PWD/$t" 2>/dev/null | python3 -c "
import sys, re, html
m = re.search(r'<pre id=\"__out\">(.*?)</pre>', sys.stdin.read(), re.S)
print(re.sub(r'\n\s*\n+', '\n', html.unescape(m.group(1)))[:900] if m else 'NO OUTPUT')")
  rm -f "$t"
  echo "== $post"; echo "$out"
  case "$out" in *ERROR*|"NO OUTPUT") fails=$((fails + 1)) ;; esac
done < tests/demos.txt
echo "$fails demo(s) with errors"
[ "$fails" -eq 0 ]
