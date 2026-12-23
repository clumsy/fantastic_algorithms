#!/bin/sh
# Check the page colours of the reading settings bar (docs/theme.js) in headless Chrome: "colours" opens a row
# with one picker per colour, each showing the theme's current value; picking a colour changes the page at once
# and is saved for that theme only; another theme keeps its own colours; a reload applies the saved ones before
# the page is shown; "reset colours" goes back to the theme's defaults.
# usage: tests/reader.sh [post]      CHROME=/path/to/chrome to override
set -e
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
[ -x "$CHROME" ] || CHROME=$(command -v google-chrome || command -v chromium || true)
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME" >&2; exit 1; }
post=${1:-dijkstra}
t="docs/$post/__reader.html"
profile=$(mktemp -d)
trap 'rm -rf docs/*/__reader.html "$profile"' EXIT INT TERM

run() {     # run(javascript that pushes "ok ..." / "FAIL ..." lines to R); one browser profile, so localStorage carries over
  cp "docs/$post/index.html" "$t"
  printf '%s\n' "<script>window.addEventListener('error',e=>{window.__err=(window.__err||'')+e.message});
const wait = ms => new Promise(r => setTimeout(r, ms));
const check = (cond, what) => R.push((cond ? 'ok   ' : 'FAIL ') + what);
const v = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
const bg = () => getComputedStyle(document.body).backgroundColor;
let R = [];
function done() { if (window.__err) R.push('FAIL page error ' + window.__err); const d = document.createElement('pre'); d.id = '__out'; d.textContent = R.join('\n'); document.body.appendChild(d); }
window.addEventListener('load', () => setTimeout(async () => { try { $1 } catch (e) { R.push('FAIL ' + e) } done(); }, 300));</script>" >> "$t"
  "$CHROME" --headless=new --disable-gpu ${UA:+"--user-agent=$UA"} --user-data-dir="$profile" --window-size=1200,900 --virtual-time-budget=20000 --timeout=60000 --dump-dom "file://$PWD/$t" 2>/dev/null | python3 -c "
import sys, re, html
m = re.search(r'<pre id=\"__out\">(.*?)</pre>', sys.stdin.read(), re.S)
print(html.unescape(m.group(1)) if m else 'FAIL no output')"
}

first=$(run "
  localStorage.clear(); localStorage.setItem('theme', 'light');
  document.querySelector('.theme-switch a[data-theme=light]').click();
  const row = document.getElementById('reader-colours'), btn = [...document.querySelectorAll('.reader-bar button')].find(b => b.textContent === 'colours');
  check(row && getComputedStyle(row).display === 'none', 'the colour row is closed at first');
  btn.click();
  check(getComputedStyle(row).display !== 'none' && btn.getAttribute('aria-expanded') === 'true', 'colours opens the row');
  const pick = k => row.querySelector('input[data-colour=' + k + ']');
  check(row.querySelectorAll('input[type=color]').length === 7, 'one picker per page colour');
  check(pick('bg').value === '#ffffff' && pick('link').value === '#341f97' && pick('heading').value === '#9a3412', 'pickers show the light theme values');
  const set = (k, c) => { pick(k).value = c; pick(k).dispatchEvent(new Event('input')); };
  set('bg', '#fdf6e3'); set('link', '#0066cc');
  check(bg() === 'rgb(253, 246, 227)', 'a new background shows at once');
  check(v('--link') === '#0066cc' && getComputedStyle(document.querySelector('article a[href]')).color === 'rgb(0, 102, 204)', 'a new link colour shows at once');
  const mjx = document.querySelector('mjx-container');
  check(!mjx || getComputedStyle(mjx).color === 'rgb(0, 102, 204)', 'maths follows the link colour');
  set('code', '#eeeeee');
  check(v('--code-bg') === '#eeeeee' && v('--code-inline-bg') === '#eeeeee', 'the code colour sets the panel and inline code');
  check(JSON.parse(localStorage.getItem('colours')).light.bg === '#fdf6e3', 'saved for the light theme');
  document.querySelector('.theme-switch a[data-theme=dark]').click(); await wait(50);
  check(bg() === 'rgb(30, 30, 34)', 'the dark theme keeps its own background');
  check(pick('bg').value === '#1e1e22', 'pickers follow the theme switch');
  set('heading', '#ff0000');
  const saved = JSON.parse(localStorage.getItem('colours'));
  check(saved.dark.heading === '#ff0000' && saved.light.bg === '#fdf6e3' && !saved.dark.bg, 'each theme saves only its own colours');
  document.querySelector('.theme-switch a[data-theme=light]').click(); await wait(50);
  check(bg() === 'rgb(253, 246, 227)' && v('--heading') === '#9a3412', 'back in light: its colours return, the dark heading does not');
")
second=$(run "
  check(bg() === 'rgb(253, 246, 227)' && v('--link') === '#0066cc', 'a reload applies the saved colours');
  const row = document.getElementById('reader-colours');
  [...document.querySelectorAll('.reader-bar button')].find(b => b.textContent === 'colours').click();
  row.querySelector('button').click();
  check(bg() === 'rgb(255, 255, 255)' && v('--link') === '#341f97', 'reset colours restores the theme defaults');
  check(row.querySelector('input[data-colour=bg]').value === '#ffffff', 'and the pickers show them');
  const saved = JSON.parse(localStorage.getItem('colours') || '{}');
  check(!saved.light && saved.dark && saved.dark.heading === '#ff0000', 'reset clears only the current theme');
  localStorage.setItem('colours', '{\"light\": {\"bg\": \"red; color: x\", \"fg\": 5}}');
  window.dispatchEvent(new StorageEvent('storage', { key: 'colours' })); await wait(50);
  check(bg() === 'rgb(255, 255, 255)', 'values that are not #rrggbb are ignored');
  localStorage.setItem('colours', 'not json'); window.dispatchEvent(new StorageEvent('storage', { key: 'colours' })); await wait(50);
  check(bg() === 'rgb(255, 255, 255)' && !window.__err, 'a broken saved value is ignored');
  localStorage.setItem('colours', '{\"light\": {\"bg\": \"#000000\"}, \"dark\": {\"heading\": \"#ff0000\"}}');
  window.dispatchEvent(new StorageEvent('storage', { key: 'colours' })); await wait(50);
  check(bg() === 'rgb(255, 255, 255)', 'a saved background the text cannot be read on is dropped');
  const pk = document.querySelector('#reader-colours input[data-colour=bg]'); pk.value = '#ffffff'; pk.dispatchEvent(new Event('input'));
  check(!JSON.parse(localStorage.getItem('colours') || '{}').light, 'a picker that sends the current colour saves nothing');
  const faces = await document.fonts.load(\"22px 'Charis SIL'\", 'Dijkstra');
  check([...document.querySelectorAll('.reader-bar select option')].some(o => o.value === 'charis' && o.textContent === 'Charis SIL'), 'Charis SIL is in the font menu');
  check(faces.length >= 1 && document.fonts.check(\"22px 'Charis SIL'\", 'Dijkstra'), 'Charis SIL loads from Google Fonts for readers without Iowan Old Style');
  check(getComputedStyle(document.documentElement).colorScheme.includes('only'), 'the page opts out of the browser recolouring it (auto dark mode)');
  await MathJax.startup.promise;
  check(MathJax.startup.document.outputJax.name === 'CHTML', 'maths is drawn with web fonts outside Windows');
  localStorage.clear();
")
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
third=$(run "
  await MathJax.startup.promise;
  check(MathJax.startup.document.outputJax.name === 'SVG', 'maths is drawn as SVG on Windows');
  const italic = document.querySelector('article p mjx-container:not([display]) [data-mml-node=mi] use');
  check(italic && getComputedStyle(italic).strokeWidth.startsWith('35'), 'variables are bold there too');
")
all=$(printf '%s\n%s\n%s\n' "$first" "$second" "$third")
printf '%s\n' "$all"
n=$(printf '%s\n' "$all" | grep -c '^ok' || true)
bad=$(printf '%s\n' "$all" | grep -c 'FAIL' || true)
echo "reader colours: $n passed, $bad failed"
[ "$bad" -eq 0 ]
