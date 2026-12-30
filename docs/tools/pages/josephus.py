import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Forty-one people stand in a circle. Going round, every third one has to
leave, until a single person is left. Where do you stand if you want to be
that person? In place $31$, and you can work it out in your head.</p>
<p>This is the Josephus problem, with $n$ people and every $k$-th one
removed. Simulating it takes $O(nk)$ steps with a
list, or $O(n \log n)$ with a Fenwick tree to find the next person. A
recurrence gives the survivor in $O(n)$, a closed form for $k = 2$ in
$O(1)$, and a pass-at-a-time version in $O(k \log n)$, which handles a
billion people. It is a classic of recursion and of the binary number
system, and a step in some proofs and puzzles; the story is from
Flavius Josephus, who by his own account survived a suicide pact in
67 AD, though not, as far as he says, by counting. I like it because,
numbering people from $1$, the answer for $k = 2$ is $n$ with its top
binary digit moved to the end.</p>

<h3 id="the-recurrence">The Recurrence</h3>
<p>Number the people $0$ to $n - 1$ and count from person $0$. The first
one removed is $k - 1$ (mod $n$). Then counting continues from person $k$,
and the remaining $n - 1$ people form the same problem, renumbered so that
person $k$ is the new $0$. So if $J(n)$ is the survivor's number,
$$J(1) = 0, \qquad J(n) = (J(n - 1) + k) \bmod n,$$
one addition per person: $O(n)$, with $O(1)$ memory.</p>
<p>For $k = 3$, start with one person, $0$. For two people it is
$(0 + 3) \bmod 2 = 1$, for three $(1 + 3) \bmod 3 = 1$, for four
$(1 + 3) \bmod 4 = 0$ and for five $(0 + 3) \bmod 5 = 3$. Each line needs
only the one before it.</p>
<img src="img/circle.svg" alt="ten people in a circle with k = 3, each labelled with the round in which they are removed, person 3 surviving; next to it the survivors for k = 2 and n from 1 to 16: 0 at every power of two, otherwise climbing by 2" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="every-second-person">Every Second Person</h3>
<p>For $k = 2$ the first pass round the circle removes every odd-numbered
person. If $n = 2m$ is even, the survivors $0, 2, \dots, 2m - 2$ are the
same problem with $m$ people, doubled: $J(2m) = 2J(m)$. If $n = 2m + 1$,
the pass also removes person $0$ at the wrap, and $J(2m + 1) = 2J(m) + 2$.
Unrolling these gives $J(n) = 2\,(n - 2^{\lfloor \log_2 n \rfloor})$. To
check it, write $n = 2^L + l$ with $0 \le l < 2^L$ and suppose $J(m) = 2(m - 2^{L-1})$
for the smaller $m$. For even $n$, $m = 2^{L-1} + l/2$, and $2J(m) = 2l$; for odd
$n$, $m = 2^{L-1} + (l - 1)/2$, and $2J(m) + 2 = 2(l - 1) + 2 = 2l$. Both are
$2(n - 2^L)$. So at every power of two the survivor is $0$, and each extra
person moves it two places on. In binary, with people numbered from $1$, that is the top bit
of $n$ moved to the bottom.</p>
<p>The same pass-at-a-time view works for any small $k$: one trip round
the circle removes $\lfloor n/k \rfloor$ people, leaving a problem with
$n - \lfloor n/k \rfloor$ people whose answer maps back with a little
arithmetic. Each trip shrinks $n$ by a factor $(k - 1)/k$, so the
recursion has depth $O(k \log n)$. The tests check the recurrence, the
closed form and this version against simulation; $J(10^9, 2) = 926{,}258{,}176$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>josephus(n, k) {                       # people 0 .. n-1
  j <- 0
  for m in 2 .. n: j <- (j + k) mod m
  return j
}
josephus_two(n) = 2 * (n - 2^floor(log2 n))
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the eliminations, then try a different circle. The
survivor computed by the recurrence is shown first; the player confirms
it by simulation.</p>
'''
demo_js = ESC + r'''

const JO_CODE = ['count k people round the circle', 'remove the k-th; continue from the next', 'one left: the survivor, as J(n) predicted'];
let joPlayer = null, joN = 10;
function joDraw(f) {
    const n = joN, cx = 240, cy = 150, R = Math.min(125, 40 + n * 4), r = Math.max(6, Math.min(15, 330 / n));
    let svg = '<svg viewBox="0 0 480 300" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the circle">';
    for (let p = 0; p < n; p++) {
        const a = Math.PI / 2 - 2 * Math.PI * p / n, x = cx + R * Math.cos(a), y = cy - R * Math.sin(a), gone = f.gone.has(p), hot = p === f.cur;
        svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + (hot ? '#f4b6b6' : gone ? 'none' : p === f.survivor ? '#dde6ff' : 'white') + '" stroke="' + (hot ? 'red' : gone ? '#999999' : 'black') + '"' + (gone && !hot ? ' stroke-dasharray="2,2"' : '') + '/>';
        if (n <= 24 || p % 5 === 0 || p === f.survivor) svg += '<text x="' + x.toFixed(1) + '" y="' + (y + r / 3).toFixed(1) + '" text-anchor="middle" font-size="' + Math.max(8, Math.min(12, r)) + '"' + (gone && !hot ? ' fill="gray"' : '') + '>' + p + '</text>';
    }
    svg += '<text x="' + cx + '" y="' + (cy + 5) + '" text-anchor="middle" font-size="13" fill="gray">' + (n - f.gone.size) + ' left</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function joAsk(f, g, player) {
    if (g.line !== 1) return null;
    const left = player.frames().filter(x => x.line > 0).map(x => x.line === 1 ? x.cur : x.survivor).filter(p => !g.gone.has(p)).sort((a, b) => a - b), at = left.indexOf(g.cur), n = left.length;
    const c = Player.choices(g.cur, [left[(at + 1) % n], left[(at + n - 1) % n]]), k = document.getElementById('jok').value;
    return c && { ...c, q: (f.line === 0 ? 'Counting begins.' : f.cur + ' is gone.') + ' Who is the next to go?', why: 'Count to ' + k + ', ' + (f.line === 0 ? 'and begin with the first person.' : 'beginning with the one after ' + f.cur + ', and leave out all who are gone.') };
}

function joRun() {
    joN = +document.getElementById('jon').value; const k = +document.getElementById('jok').value;
    const order = eliminationOrder(joN, k), J = josephus(joN, k), gone = new Set();
    const frames = [{ line: 0, gone: new Set(), cur: -1, survivor: -1, note: joN + ' people, every ' + k + (k === 2 ? 'nd' : k === 3 ? 'rd' : 'th') + ' removed; the recurrence says person ' + J + ' survives' + (k === 2 ? ' (and so does 2(n - 2^' + Math.floor(Math.log2(joN)) + ') = ' + josephusTwo(joN) + ')' : '') }];
    order.slice(0, -1).forEach((p, i) => { frames.push({ line: 1, gone: new Set(gone), cur: p, survivor: -1, note: 'round ' + (i + 1) + ': person ' + p + ' is removed' }); gone.add(p); });
    frames.push({ line: 2, gone: new Set(gone), cur: -1, survivor: order[joN - 1], note: 'person ' + order[joN - 1] + ' survives, as J(' + joN + ', ' + k + ') = ' + J + ' said' });
    if (!joPlayer) joPlayer = new Player(document.getElementById('joplayer'), { code: JO_CODE, frames: [], draw: joDraw, ask: joAsk });
    joPlayer.load(frames);
    joPlayer.go(0);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>people <select id="jon" onchange="joRun()"><option>7</option><option selected>10</option><option>16</option><option>41</option><option>100</option></select></label>
  <label>every <select id="jok" onchange="joRun()"><option>2</option><option selected>3</option><option>5</option><option>7</option></select></label>
  <div id="joplayer"></div>
</div>'''
further = [
 '<li>Concrete Mathematics, section 1.3 - Graham, Knuth and Patashnik, the Josephus problem and the binary trick.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - finding the k-th person still in the circle in O(log n).</li>',
]
page('josephus/index.html', 'Josephus Problem', body, 'cores/josephus.js', demo_js, demo_html, 'joRun();', further)
