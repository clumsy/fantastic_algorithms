import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have the plan of a hall on squared paper, and some of the squares
are taken by pillars. Where does the largest rectangular carpet fit? Even
a small hall has thousands of rectangles to try.</p>
<p>The histogram method looks at one row at a time instead. It works for
several questions about rectangles in a $0/1$ grid. How large is the largest all-ones rectangle? The largest square? How
many all-ones rectangles are there? Trying every rectangle costs
$O(R^2 C^2)$ for $R$ rows and $C$ columns, more if each is checked
cell by cell. Sweep the rows instead, keep for every column the number of
consecutive ones ending at the current row, and each of these questions
becomes a question about a histogram that a monotonic stack answers in
$O(C)$. The whole grid takes $O(RC)$, linear in its size. Free space on
a floor plan, the largest empty region in an image mask, and LeetCode
problems 85, 221 and 1504 are all this. I like it because a
two-dimensional search collapses into one dimension by remembering a
single number per column.</p>

<h3 id="a-histogram-per-row">A Histogram per Row</h3>
<p>Fix a row $r$ and let $h[c]$ be the number of consecutive ones in
column $c$ ending at row $r$: $h[c] = h[c] + 1$ if the cell is $1$, and
$0$ otherwise, an $O(C)$ update from the previous row. An all-ones
rectangle with its bottom edge on row $r$, spanning columns $l$ to $c$,
can be at most $\min(h[l..c])$ tall, and every height up to that works.
So the rectangles with bottom edge on row $r$ are exactly the rectangles
that fit under the histogram $h$, and every all-ones rectangle has its
bottom edge on some row.</p>
<img src="img/grid.svg" alt="a 0/1 grid down to row 4 with blue bars showing the runs of ones ending there, 2 4 5 5 1 2 5 3, and a red rectangle 4 high over columns 1 to 3, area 12" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="three-questions">Three Questions, One Stack</h3>
<p>All three questions need, for each bar, the nearest lower bar on the
left or right, and a stack of bars with increasing heights gives those
in one pass, each bar pushed and popped once (see the
<a href="../largest-rectangle/index.html">Largest Rectangle in a Histogram</a>).</p>
<p><b>Largest rectangle.</b> When a bar is popped, the bar that popped it
is its right limit and the bar below it on the stack its left limit; its
rectangle is its height times that width. The best over all rows is the
answer.</p>
<p><b>Largest square.</b> The same popped bar, with height $h$ and width
$w$, holds a square of side $\min(h, w)$. (The DP
$s[r][c] = 1 + \min(s[r-1][c], s[r][c-1], s[r-1][c-1])$ is the other
well-known solution.)</p>
<p><b>Counting.</b> Let $\text{cnt}[c]$ be the number of rectangles under
the histogram whose bottom-right corner is at column $c$:
$\sum_{l \le c} \min(h[l..c])$. If $p$ is the nearest bar to the left
that is lower than $h[c]$, every start $l$ in $(p, c]$ has minimum
$h[c]$, and every start at or before $p$ has the same minimum as it does
for $p$. So $\text{cnt}[c] = \text{cnt}[p] + h[c] \cdot (c - p)$, and the
stack finds $p$. Summing $\text{cnt}$ over all columns and all rows
counts every all-ones rectangle once, by its bottom-right corner.</p>
<p>Take bars of height $2$, $1$ and $3$. The first gives $2$ rectangles.
The second has no lower bar to its left, so it gives $1 \cdot 2 = 2$. For
the third, the nearest lower bar is the second, so it gives
$2 + 3 \cdot 1 = 5$. That makes nine, and none of them had to be drawn.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>histogram_method(grid) {
  h <- [0] * C
  for r in 0 .. R - 1 {
    for c: h[c] <- grid[r][c] ? h[c] + 1 : 0
    stack <- empty; cnt <- [0] * C
    for c in 0 .. C - 1 {
      while stack not empty and h[top] >= h[c]: pop        # also: score the popped bar's rectangle
      p <- top of stack, or -1
      cnt[c] <- (p >= 0 ? cnt[p] : 0) + h[c] * (c - p)
      push c
    }
    count += sum(cnt)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click cells to flip them, or draw a random grid. Step through the rows:
each step shows the histogram of runs ending at that row, the largest
rectangle standing on it, and how many rectangles have their bottom edge
there. The growth chart compares trying every rectangle (with prefix
sums, $O(1)$ per rectangle) with the histogram method on $n \times n$
grids.</p>
'''
demo_js = ESC + r'''

const HM_CODE = ['h[c] <- run of ones in column c ending at row r', 'the stack: largest rectangle and counts on this histogram', 'the best over all rows, and the total count'];
let hmPlayer = null, hmG = [];
function hmDraw(f) {
    const R = hmG.length, Cn = hmG[0].length, S = 26, L = 10, T = 10;
    let svg = '<svg id="hmsvg" viewBox="0 0 ' + (L + Cn * S + 10) + ' ' + (T + R * S + 10) + '" width="' + (L + Cn * S + 10) + '" style="max-width: 100%; cursor: pointer;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the grid; click a cell to flip it">';
    hmG.forEach((row, r) => row.forEach((v, c) => svg += '<rect data-r="' + r + '" data-c="' + c + '" x="' + (L + c * S) + '" y="' + (T + r * S) + '" width="' + S + '" height="' + S + '" fill="' + (v ? '#999999' : 'none') + '" fill-opacity="' + (r <= f.r ? 0.45 : 0.2) + '" stroke="#999999" stroke-width="0.7"/>'));
    if (f.r >= 0) {
        f.h.forEach((v, c) => { if (v) svg += '<rect x="' + (L + c * S + 4) + '" y="' + (T + (f.r + 1 - v) * S + 3) + '" width="' + (S - 8) + '" height="' + (v * S - 6) + '" fill="#dde6ff" fill-opacity="0.6" stroke="blue" stroke-width="1.3" pointer-events="none"/>'; });
        svg += '<line x1="' + (L - 4) + '" y1="' + (T + (f.r + 1) * S) + '" x2="' + (L + Cn * S + 4) + '" y2="' + (T + (f.r + 1) * S) + '" stroke="blue" stroke-width="2"/>';
    }
    const b = f.rect;
    if (b && b.area) svg += '<rect x="' + (L + b.left * S + 1) + '" y="' + (T + b.top * S + 1) + '" width="' + ((b.right - b.left) * S - 2) + '" height="' + ((b.bottom - b.top) * S - 2) + '" fill="none" stroke="red" stroke-width="2.5" pointer-events="none"/>';
    return svg + '</svg>';
}
function hmRun() {
    const frames = [], R = hmG.length;
    let best = { area: 0 }, total = 0;
    histograms(hmG, (r, h) => {
        const b = largestInHistogram(h), here = cornerCounts(h).reduce((s, v) => s + v, 0);
        total += here;
        const rect = { area: b.area, top: r + 1 - b.height, left: b.left, bottom: r + 1, right: b.right };
        if (b.area > best.area) best = rect;
        frames.push({ line: 1, r, h: h.slice(), rect, note: 'row ' + r + ': h = [' + h.join(', ') + ']; the largest rectangle on it has area ' + b.area + ', and ' + here + ' rectangles have their bottom edge here' });
    });
    const sq = largestOnesSquare(hmG);
    frames.unshift({ line: 0, r: -1, h: [], rect: null, note: R + ' x ' + hmG[0].length + ' grid' });
    frames.push({ line: 2, r: R - 1, h: frames[frames.length - 1].h, rect: best, note: 'largest rectangle: area ' + best.area + '; largest square: side ' + sq + '; ' + total + ' all-ones rectangles in all' });
    if (!hmPlayer) {
        hmPlayer = new Player(document.getElementById('hmplayer'), { code: HM_CODE, frames: [], draw: hmDraw });
        document.getElementById('hmplayer').addEventListener('click', ev => { const t = ev.target; if (t.dataset && t.dataset.r !== undefined) { hmG[+t.dataset.r][+t.dataset.c] ^= 1; hmRun(); } });
    }
    hmPlayer.load(frames);
    hmPlayer.go(1e9);
}
function hmRandom() { const p = 0.55 + Math.random() * 0.3; hmG = Array.from({ length: 10 }, () => Array.from({ length: 14 }, () => +(Math.random() < p))); hmRun(); }
function hmGrowth() {
    growthChart(document.getElementById('hmgrowth'), { sizes: [40, 80, 160],
        make: n => Array.from({ length: n }, () => Array.from({ length: n }, () => +(Math.random() < 0.9))),
        methods: [{ name: 'histogram method', run: g => countOnesRectangles(g), order: n => n * n },
                  { name: 'every rectangle', run: g => { const n = g.length, m = g[0].length, P = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
                        for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) P[i + 1][j + 1] = P[i][j + 1] + P[i + 1][j] - P[i][j] + g[i][j];
                        let c = 0; for (let a = 0; a < n; a++) for (let b = a + 1; b <= n; b++) for (let l = 0; l < m; l++) for (let r = l + 1; r <= m; r++) if (P[b][r] - P[a][r] - P[b][l] + P[a][l] === (b - a) * (r - l)) c++; return c; }, order: n => n ** 4 }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="hmRandom()">Random grid</button>
  <div id="hmplayer"></div>
  <div id="hmgrowth"></div>
</div>'''
further = [
 '<li><a href="../largest-rectangle/index.html">Largest Rectangle in a Histogram</a> - the stack on one histogram, step by step.</li>',
 '<li><a href="../monotonic-queue/index.html">Monotonic Queue</a> - the same discarding of useless values, over a sliding window.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - another sweep that turns a 2D question into 1D ones.</li>',
]
page('histogram-method/index.html', 'Histogram Method', body, 'cores/histogram-method.js', demo_js, demo_html, 'hmRandom(); hmGrowth();', further)
