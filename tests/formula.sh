#!/bin/sh
# Check the named-formula boxes (docs/formula.js) in headless Chrome: a named formula has a dotted underline and no
# box at first; a click opens one box under it with the formula typeset by MathJax; a click on another formula moves
# the box there; a second click, Escape or a click elsewhere closes it; Enter opens it from the keyboard.
# usage: tests/formula.sh [post]      CHROME=/path/to/chrome to override
set -e
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
[ -x "$CHROME" ] || CHROME=$(command -v google-chrome || command -v chromium || true)
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME" >&2; exit 1; }
post=${1:-chinese-remainder}
t="docs/$post/__formula.html"
trap 'rm -f docs/*/__formula.html' EXIT INT TERM
cp "docs/$post/index.html" "$t"
printf '%s\n' "<script>window.addEventListener('error',e=>{window.__err=(window.__err||'')+e.message});
const wait = ms => new Promise(r => setTimeout(r, ms));
window.addEventListener('load', () => setTimeout(async () => { const R = []; const check = (c, w) => R.push((c ? 'ok   ' : 'FAIL ') + w);
  try {
    const f = [...document.querySelectorAll('article .formula')], boxes = () => document.querySelectorAll('.formula-box');
    check(f.length >= 2, 'named formulas are marked (' + f.length + ')');
    check(getComputedStyle(f[0]).textDecorationStyle === 'dotted', 'a dotted underline');
    check(boxes().length === 0, 'no box at first');
    f[0].click(); await wait(1500);
    const b = boxes()[0];
    check(boxes().length === 1 && f[0].getAttribute('aria-expanded') === 'true', 'a click opens one box');
    check(b && b.querySelector('mjx-container'), 'the formula is typeset by MathJax');
    check(b && b.getBoundingClientRect().top >= f[0].getBoundingClientRect().bottom - 1, 'the box sits under the phrase');
    f[1].click(); await wait(800);
    check(boxes().length === 1 && f[0].getAttribute('aria-expanded') === 'false' && f[1].getAttribute('aria-expanded') === 'true', 'another formula moves the box there');
    f[1].click(); await wait(100);
    check(boxes().length === 0, 'a second click closes it');
    f[0].focus(); f[0].dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await wait(300);
    check(boxes().length === 1, 'Enter opens it');
    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await wait(100);
    check(boxes().length === 0 && document.activeElement === f[0], 'Escape closes it and returns focus');
    f[0].click(); await wait(300); document.querySelector('h1').click(); await wait(100);
    check(boxes().length === 0, 'a click elsewhere closes it');
    const t = document.querySelector('article .term');
    check(t && getComputedStyle(t).textDecorationStyle === 'dotted', 'a maths term is marked too');
    if (t) { t.click(); await wait(1200); const tb = document.querySelector('.formula-box.term-box');
      check(tb && tb.textContent.length > 20 && t.getAttribute('aria-expanded') === 'true', 'a click on a term opens its definition');
      t.click(); await wait(100); check(!document.querySelector('.formula-box'), 'and a second click closes it'); }
    const hov = matchMedia('(hover: hover) and (pointer: fine)').matches, g = f[f.length - 1];
    if (hov) {
      g.dispatchEvent(new MouseEvent('mouseover', { bubbles: true })); await wait(1200);
      check(boxes().length === 1 && g.getAttribute('aria-expanded') === 'true', 'with a mouse, resting on a formula opens its box');
      g.dispatchEvent(new MouseEvent('mouseout', { bubbles: true, relatedTarget: document.querySelector('h1') })); await wait(600);
      check(boxes().length === 0, 'and moving away closes it');
      g.dispatchEvent(new MouseEvent('mouseover', { bubbles: true })); await wait(1200); g.click(); await wait(100);
      g.dispatchEvent(new MouseEvent('mouseout', { bubbles: true, relatedTarget: document.querySelector('h1') })); await wait(600);
      check(boxes().length === 1, 'a click pins a box opened by hovering');
      document.querySelector('h1').click(); await wait(100);
    } else R.push('skip hover checks: no mouse in this browser');
    const names = [...document.querySelectorAll('article .term')].map(e => e.getAttribute('data-def'));
    check(names.length === new Set(names).size, 'each term is marked once per post');
  } catch (e) { R.push('FAIL ' + e); }
  if (window.__err) R.push('FAIL page error ' + window.__err);
  const d = document.createElement('pre'); d.id = '__out'; d.textContent = R.join('\n'); document.body.appendChild(d); }, 2500));</script>" >> "$t"
out=$("$CHROME" --headless=new --disable-gpu --window-size=1400,1000 --virtual-time-budget=30000 --timeout=60000 --dump-dom "file://$PWD/$t" 2>/dev/null | python3 -c "
import sys, re, html
m = re.search(r'<pre id=\"__out\">(.*?)</pre>', sys.stdin.read(), re.S)
print(html.unescape(m.group(1)) if m else 'FAIL no output')")
echo "$out"
bad=$(echo "$out" | grep -c FAIL || true)
python3 - <<'EOF' || bad=$((bad + 1))
import re, sys
sys.path.insert(0, "docs/tools"); sys.dont_write_bytecode = True
from formulas import wrap
ok1 = re.search(r'<span class="formula"[^>]*><em>Möbius</em> transform</span>', wrap("the <em>Möbius</em> transform undoes it", "any-post")) is not None     # no post writes a name like that at the moment
h = open("docs/polygon-area/index.html").read()
ok2 = re.search(r'data-aka="Pick&#x27;s formula"', h) is not None
h = open("docs/lattice-points/index.html").read()
ok3 = re.search(r'data-aka="Pick&#x27;s theorem"[^>]*>Pick\'s formula<', h) is not None
ok4 = re.search(r'data-where="[^"]*the area of a polygon', h) is not None
for ok, what in ((ok1, "a name across <em> tags is marked whole"), (ok2, "the box lists the other names"), (ok3, "an alternative name is matched"), (ok4, "a formula says what its symbols are")):
    print(("ok   " if ok else "FAIL ") + what)
sys.exit(0 if ok1 and ok2 and ok3 and ok4 else 1)
EOF
echo "formula boxes on $post: $bad failed"
[ "$bad" -eq 0 ]
