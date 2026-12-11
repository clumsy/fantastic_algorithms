#!/bin/sh
# Check the margins that docs/toc.js and docs/cue.js add to a post, in headless Chrome. The contents list: it is shown only when the margin
# is wide enough, the highlighted entry follows the section being read as the page scrolls, a link picked
# from the list stays highlighted even when its section is too near the end of the page to reach the top,
# and scrolling afterwards hands the highlight back to the scroll position. The cue card: it sits in the right
# margin, shows the cue of the section being read (or the last one before it), and figures moved into it leave
# the text only while the card is shown.
# usage: tests/toc.sh [post]      CHROME=/path/to/chrome to override
set -e
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
[ -x "$CHROME" ] || CHROME=$(command -v google-chrome || command -v chromium || true)
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME" >&2; exit 1; }
post=${1:-dijkstra}
t="docs/$post/__toc.html"
trap 'rm -f docs/*/__toc.html' EXIT INT TERM

run() {     # run(window size, javascript that returns an array of "ok ..." / "FAIL ..." lines through done(R))
  cp "docs/$post/index.html" "$t"
  printf '%s\n' "<script>window.addEventListener('error',e=>{window.__err=(window.__err||'')+e.message});
const wait = ms => new Promise(r => setTimeout(r, ms));
function done(R) { if (window.__err) R.push('FAIL page error ' + window.__err); const d = document.createElement('pre'); d.id = '__out'; d.textContent = R.join('\n'); document.body.appendChild(d); }
window.addEventListener('load', () => setTimeout(async () => { const R = []; try { $2 } catch (e) { R.push('FAIL ' + e) } done(R); }, 300));</script>" >> "$t"
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size="$1" --virtual-time-budget=30000 --timeout=60000 --dump-dom "file://$PWD/$t" 2>/dev/null | python3 -c "
import sys, re, html
m = re.search(r'<pre id=\"__out\">(.*?)</pre>', sys.stdin.read(), re.S)
print(html.unescape(m.group(1)) if m else 'FAIL no output')"
  rm -f "$t"
}

# a wide window: the list is shown, and its highlight follows scrolling, clicks and the end of the page
wide=$(run 1400,2000 "
  const nav = document.querySelector('nav.toc'), links = [...nav.querySelectorAll('a')], heads = [...document.querySelectorAll('article h3[id]')];
  const cur = () => links.findIndex(a => a.classList.contains('current'));
  const check = (cond, what) => R.push((cond ? 'ok   ' : 'FAIL ') + what);
  const scrollTo = async y => { window.scrollTo({ top: y, behavior: 'instant' }); window.dispatchEvent(new Event('wheel')); await wait(50); window.dispatchEvent(new Event('scroll')); await wait(50); };
  check(nav.classList.contains('shown') && getComputedStyle(nav).display !== 'none', 'shown beside a wide text column');
  check(links.length === heads.length && links.every((a, i) => a.getAttribute('href') === '#' + heads[i].id), 'one entry per section heading, in order');
  check(links.filter(a => a.classList.contains('current')).length === 1 && cur() === 0, 'the first section is highlighted at the top');
  const ymax = document.documentElement.scrollHeight - innerHeight, reach = heads.map((h, i) => i).filter(i => heads[i].getBoundingClientRect().top + scrollY - 40 <= ymax - 5);
  for (const i of [...new Set([1, Math.floor(reach.length / 2), reach[reach.length - 1]])]) {
    await scrollTo(heads[i].getBoundingClientRect().top + window.scrollY - 40);
    check(cur() === i, 'scrolled to ' + heads[i].id + ': highlighted ' + (links[cur()] || {}).textContent);
    check(links[i].getAttribute('aria-current') === 'location' && links.filter(a => a.hasAttribute('aria-current')).length === 1, 'aria-current marks only ' + heads[i].id);
  }
  await scrollTo(heads[2].getBoundingClientRect().top + window.scrollY - 300);
  check(cur() === 1, 'a heading still below the line does not take the highlight yet');
  await scrollTo(document.documentElement.scrollHeight);
  check(cur() === heads.length - 1, 'the bottom of the page highlights the last section');
  await scrollTo(0);
  // a section whose heading cannot scroll up to the line, because the page ends first: by scroll position
  // alone the highlight would go to the last section, so only the picked state keeps it
  const maxY = document.documentElement.scrollHeight - innerHeight, top = h => h.getBoundingClientRect().top + scrollY;
  let pick = heads.findIndex((h, i) => i < heads.length - 1 && top(h) - 80 > maxY);
  if (pick < 0) R.push('ok   (every section of this post can reach the top, so the picked-section check is skipped)');
  else {
    links[pick].click(); await wait(400); window.dispatchEvent(new Event('scroll')); await wait(50);   // let the jump to the section finish
    check(cur() === pick, 'a section picked from the list stays highlighted near the end of the page (' + heads[pick].id + ', got ' + (links[cur()] || {}).textContent + ')');
  }
  await scrollTo(0);
  check(cur() === 0, 'scrolling again releases the picked section (y ' + Math.round(scrollY) + ', highlighted ' + (links[cur()] || {}).textContent + ', hash ' + location.hash + ')');
  location.hash = '#' + heads[3].id; await wait(400); window.dispatchEvent(new Event('scroll')); await wait(50);
  check(cur() === 3, 'following a heading link highlights its section');
  check(heads.every(h => h.querySelector('a.heading-link[href=\"#' + h.id + '\"]')), 'every heading links to itself');
  // the margin cue on the right follows the same sections
  const card = document.querySelector('aside.cue-card'), cued = [...document.querySelectorAll('aside.cues figure.cue')].map(f => f.dataset.section);
  check(card && cued.length > 0, 'the post has margin cues (' + cued.length + ')');
  if (card && cued.length) {
    await scrollTo(0);
    check(card.classList.contains('shown') && card.dataset.section === 'introduction' && card.querySelector('figcaption'), 'the introduction cue is shown at the top');
    const r = card.getBoundingClientRect(), w = document.getElementById('wrapper').getBoundingClientRect();
    check(r.left >= w.right && r.right <= innerWidth && Math.abs(r.width - nav.getBoundingClientRect().width) < 2, 'the card sits in the right margin, as wide as the contents list');
    const later = cued.filter(id => id !== 'introduction' && reach.includes(heads.findIndex(h => h.id === id)));
    if (later.length) {
      const id = later[later.length - 1];
      await scrollTo(document.getElementById(id).getBoundingClientRect().top + scrollY - 40);
      check(card.dataset.section === id, 'scrolling to ' + id + ' shows its cue (got ' + card.dataset.section + ')');
      const next = heads.findIndex(h => h.id === id) + 1;
      if (next < heads.length && !cued.includes(heads[next].id) && reach.includes(next)) {
        await scrollTo(heads[next].getBoundingClientRect().top + scrollY - 40);
        check(card.dataset.section === id, 'a section without a cue keeps the previous one');
      }
    }
    const moved = [...document.querySelectorAll('.cue-moved')];
    for (const m of moved) {
      check(getComputedStyle(m.firstElementChild).display === 'none', 'the moved figure in ' + m.dataset.section + ' leaves the text while the margin is shown');
      await scrollTo(document.getElementById(m.dataset.section).getBoundingClientRect().top + scrollY - 40);
      check(card.dataset.section === m.dataset.section && card.querySelector('svg, img'), '... and appears in the card');
    }
  }
")
# a narrow window: no room in the margin, so the list stays hidden
narrow=$(run 700,900 "
  const nav = document.querySelector('nav.toc');
  R.push((nav && !nav.classList.contains('shown') && getComputedStyle(nav).display === 'none' ? 'ok   ' : 'FAIL ') + 'hidden in a narrow window (' + (nav ? nav.className + ', display ' + getComputedStyle(nav).display : 'no list') + ', margin ' + Math.round(document.getElementById('wrapper').getBoundingClientRect().left) + 'px, window ' + innerWidth + 'px)');
  const card = document.querySelector('aside.cue-card');
  R.push((!card || getComputedStyle(card).display === 'none' ? 'ok   ' : 'FAIL ') + 'the margin cue is hidden in a narrow window');
  for (const m of document.querySelectorAll('.cue-moved')) R.push((getComputedStyle(m.firstElementChild).display !== 'none' ? 'ok   ' : 'FAIL ') + 'the moved figure in ' + m.dataset.section + ' stays in the text');
")
printf '%s\n%s\n' "$wide" "$narrow"
fails=$(printf '%s\n%s\n' "$wide" "$narrow" | grep -c '^FAIL' || true)
echo "$fails contents-list check(s) failed on $post"
[ "$fails" -eq 0 ]
