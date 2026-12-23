import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>One taxi firm charges $5$ to get in and $1$ per kilometre, another $2$
to get in and $2$ per kilometre. Up to $3$ kilometres you take the
second, beyond that the first. With a hundred firms, most are never the
cheapest at any distance, and the others take turns as the ride gets
longer.</p>
<p>The convex hull trick uses this to speed up dynamic
programs whose transition picks the best of many linear functions:
$$dp[i] = \min_{j < i} \big( m_j \cdot x_i + c_j \big),$$
where $m_j$ and $c_j$ depend only on $j$ and $x_i$ only on $i$. Done
directly that is $O(n^2)$; keeping the lines in a structure that answers
"which line is lowest at $x$?" makes it $O(n \log n)$, or $O(n)$ when the
queries come in order. The pattern appears in batch scheduling,
splitting a sequence into groups with a quadratic cost, some geometry
and many competitive programming problems. I like it because it turns a DP question into a picture: a set of lines
and the lowest of them.</p>

<h3 id="the-frog">The Frog</h3>
<p>A frog crosses $n$ stones of heights $h_0 < h_1 < \dots < h_{n-1}$.
It can jump from any stone to any later one, and a jump from $j$ to $i$
costs $(h_i - h_j)^2 + C$: the square of the climb plus a fixed price
per jump. Many small jumps pay $C$ often, a few big ones pay in squares.
The cheapest way to stone $i$ is</p>
$$dp[i] = \min_{j < i} \big( dp[j] + (h_i - h_j)^2 \big) + C.$$
<p>Expand the square: $dp[j] + h_j^2 - 2 h_j h_i + h_i^2$. The term $h_i^2$
is the same for every $j$, so it comes out of the minimum, and what is
left is a line in $h_i$ with slope $m_j = -2 h_j$ and intercept
$c_j = dp[j] + h_j^2$:
$$dp[i] = h_i^2 + C + \min_{j < i} \big( m_j h_i + c_j \big).$$
Each stone, once solved, contributes one line; each later stone asks for
the lowest line at its height.</p>

<h3 id="the-lower-envelope">The Lower Envelope</h3>
<p>The lowest of a set of lines, as a function of $x$, is a concave
broken line called the <em>lower envelope</em>. Each line appears on it at
most once, as one segment, and the lines appear in order of decreasing
slope from left to right. Some lines never appear at all, and they can be
thrown away. The name comes from duality: a line $y = mx + c$ is the point
$(m, c)$, and the lines on the envelope are the points on the lower hull.</p>
<img src="img/envelope.svg" alt="eight lines; the five on the lower envelope form a concave broken line in blue, three dashed ones are never the lowest, and a vertical query line meets the envelope at one point" style="display: block; width: 60%; margin: 2em auto;"/>
<p>Take the lines $2x$, $x + 4$ and $6$. The first and the last meet at
$x = 3$, at height $6$, and the middle one is at $7$ there. To the left of
that point $2x$ is lower than the middle line, and to the right $6$ is. So
the middle line is never the lowest.</p>
<p>When the lines arrive with decreasing slopes, as they do for the frog
since $h_j$ grows, the envelope is a stack. A new line enters at the
right end, and the line before it becomes useless if the new line and
the one two back meet at or below it. Pop such lines and push the new
one, just as Andrew's monotone chain builds a convex hull. Every line is
pushed and popped at most once, so maintenance costs $O(n)$ in total. A
query at $x$ is a binary search over the stack for the segment
containing $x$, $O(\log n)$. If the queries also come in increasing
order, a pointer that only moves right replaces the binary search, and
the whole DP takes $O(n)$.</p>

<h3 id="lines-in-any-order">Lines in Any Order: Li Chao Trees</h3>
<p>If the slopes arrive in no particular order, a new line may belong in
the middle of the envelope, and the stack no longer works. <a href="../li-chao-tree/index.html">Li Chao Trees</a> handles that case
without keeping the envelope at all: a segment tree over the query values
in which every node keeps the line that wins at its midpoint, with
insertions and queries in $O(\log U)$. The demo's core includes one, and
the tests use it to solve the frog with heights in any order.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(m, c) {                     # slopes decreasing
  while stack has 2 lines l1, l2 on top and (m, c) meets l1 at or below l2: pop l2
  push (m, c)
}
query(x) {
  binary search for the first line on the stack that is not beaten by the next at x
}

frog(h, C) {
  dp[0] <- 0; add(-2 * h[0], h[0]^2)
  for i in 1 .. n - 1 {
    dp[i] <- query(h[i]) + h[i]^2 + C
    add(-2 * h[i], dp[i] + h[i]^2)
  }
  return dp[n - 1]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the frog's DP on a row of stones. The top figure plots,
for every solved stone $j$, the cost of reaching height $x$ in one jump
from it, $dp[j] + (x - h_j)^2$. Each of these parabolas is its line plus
the same $x^2$, so the lowest parabola at $x$ belongs to the lowest line,
and their lower envelope (blue) is the envelope of the lines bent by
$x^2$. Stones whose line has been popped are dashed. The bottom figure
shows the stones and the cheapest route to the current one. The growth
chart compares the $O(n^2)$ DP with the convex hull trick.</p>
'''
demo_js = ESC + r'''

const CH_CODE = ['dp[0] = 0; add the line of stone 0', 'query the lowest line at h[i]', 'dp[i] = that value + h[i]^2 + C', 'add the line of stone i, popping lines it makes useless', 'dp[n - 1] is the cheapest crossing'];
let chPlayer = null, chH = null, chC = 0;
function chDraw(f) {
    const h = chH, n = h.length, W = 480, L = 30, R = 460, T = 14, B = 190;
    const x0 = h[0], x1 = h[n - 1], X = x => L + (x - x0) / (x1 - x0) * (R - L);
    const known = f.dp.filter(v => v !== null), top = Math.max(...known, 1) * 1.4 + chC, Y = y => B - Math.min(y, top) / top * (B - T);
    let svg = '<svg viewBox="0 0 ' + W + ' 296" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the cost parabolas, their envelope and the stones">';
    svg += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/>';
    const xs = Array.from({ length: 121 }, (_, k) => x0 + (x1 - x0) * k / 120), env = xs.map(() => Infinity);
    for (let j = 0; j < n; j++) if (f.dp[j] !== null) {
        const ys = xs.map(x => f.dp[j] + (x - h[j]) ** 2);
        ys.forEach((y, k) => env[k] = Math.min(env[k], y));
        svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(ys[k]).toFixed(1)).join(' L') + '" fill="none" stroke="#999999" stroke-width="0.9"' + (f.alive.includes(j) ? '' : ' stroke-dasharray="3,3"') + '/>';
    }
    svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(env[k]).toFixed(1)).join(' L') + '" fill="none" stroke="blue" stroke-width="2.2"/>';
    if (f.q !== null) {
        svg += '<line x1="' + X(h[f.q]) + '" y1="' + T + '" x2="' + X(h[f.q]) + '" y2="' + B + '" stroke="red" stroke-dasharray="4,3"/>';
        svg += '<circle cx="' + X(h[f.q]) + '" cy="' + Y(f.dp[f.q] !== null ? f.dp[f.q] - chC : env[0]) + '" r="4" fill="red"/>';
    }
    // the stones and the route
    const SY = 250, route = [];
    for (let v = f.at; v > 0 && f.par[v] !== null; v = f.par[v]) route.push([f.par[v], v]);
    route.forEach(([a, b]) => svg += '<path d="M' + X(h[a]) + ',' + SY + ' Q' + ((X(h[a]) + X(h[b])) / 2) + ',' + (SY - 22 - (X(h[b]) - X(h[a])) / 8) + ' ' + X(h[b]) + ',' + SY + '" fill="none" stroke="red" stroke-width="1.5"/>');
    h.forEach((x, j) => svg += '<rect x="' + (X(x) - 4) + '" y="' + SY + '" width="8" height="8" fill="' + (f.dp[j] !== null ? '#999999' : 'white') + '" stroke="black"/>' + (f.dp[j] !== null ? '<text x="' + X(x) + '" y="' + (SY + 20 + 11 * (j % 2)) + '" text-anchor="middle" font-size="10" fill="gray">' + f.dp[j] + '</text>' : ''));
    return svg + '</svg>';
}
function chLoad(h, C) {
    chH = h; chC = C;
    const n = h.length, dp = new Array(n).fill(null), par = new Array(n).fill(null), H = new LineHull(), owner = [];
    const alive = () => H.m.map((m, k) => owner.find(j => -2 * h[j] === m && dp[j] + h[j] * h[j] === H.c[k]));
    const frames = [];
    dp[0] = 0; H.add(-2 * h[0], h[0] * h[0]); owner.push(0);
    frames.push({ line: 0, dp: dp.slice(), par: par.slice(), alive: alive(), q: null, at: 0, note: 'stone 0 costs nothing; its line is the first on the stack' });
    for (let i = 1; i < n; i++) {
        const best = H.query(h[i]);
        dp[i] = best + h[i] * h[i] + C;
        for (let j = 0; j < i; j++) if (dp[j] + (h[i] - h[j]) ** 2 + C === dp[i]) { par[i] = j; break; }
        frames.push({ line: 2, dp: dp.slice(), par: par.slice(), alive: alive(), q: i, at: i, note: 'stone ' + i + ' (height ' + h[i] + '): the lowest line belongs to stone ' + par[i] + ', so dp[' + i + '] = ' + dp[par[i]] + ' + ' + ((h[i] - h[par[i]]) ** 2) + ' + ' + C + ' = ' + dp[i] });
        const before = H.m.length;
        H.add(-2 * h[i], dp[i] + h[i] * h[i]); owner.push(i);
        const popped = before + 1 - H.m.length;
        frames.push({ line: 3, dp: dp.slice(), par: par.slice(), alive: alive(), q: null, at: i, note: 'stone ' + i + "'s line goes on the stack" + (popped ? ', popping ' + popped + ' line' + (popped > 1 ? 's' : '') + ' it makes useless' : '') + '; ' + H.m.length + ' lines left' });
    }
    const last = frames[frames.length - 1];
    frames.push({ ...last, line: 4, note: 'the cheapest crossing costs ' + dp[n - 1] + ' with ' + (() => { let k = 0; for (let v = n - 1; v > 0; v = par[v]) k++; return k; })() + ' jumps; the O(n^2) DP agrees: ' + frogQuadratic(h, C) });
    if (!chPlayer) chPlayer = new Player(document.getElementById('chplayer'), { code: CH_CODE, frames: [], draw: chDraw });
    chPlayer.load(frames);
    chPlayer.go(1e9);
}
function chRandom() {
    const C = +document.getElementById('chc').value, h = [0];
    for (let i = 1; i < 12; i++) h.push(h[i - 1] + 2 + Math.floor(Math.random() * 8));
    chLoad(h, C);
}
function chGrowth() {
    growthChart(document.getElementById('chgrowth'), { sizes: [1000, 4000, 16000],
        make: n => { const h = [0]; for (let i = 1; i < n; i++) h.push(h[i - 1] + 1 + Math.floor(Math.random() * 20)); return h; },
        methods: [{ name: 'convex hull trick', run: h => frogHull(h, 5000), order: n => n * Math.log2(n) },
                  { name: 'O(n^2) DP', run: h => frogQuadratic(h, 5000), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>price per jump C <select id="chc" onchange="chRandom()"><option>10</option><option selected>60</option><option>300</option></select></label>
  <button onClick="chRandom()">Random stones</button>
  <div id="chplayer"></div>
  <div id="chgrowth"></div>
</div>'''
further = [
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the patterns this trick speeds up.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the monotone chain that the stack of lines mirrors.</li>',
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - the tree a Li Chao tree is built on.</li>',
]
page('convex-hull-trick/index.html', 'Convex Hull Trick', body, 'cores/convex-hull-trick.js', demo_js, demo_html, 'chRandom(); chGrowth();', further)
