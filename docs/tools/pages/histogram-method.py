import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a large room and want to lay a carpet in it. But there are pillars in the way. The carpet must be rectangular, and nobody wants to cut holes into it. How large can it be?</p>
<p>You could try every rectangle. Even in a room with twenty by twenty squares there are more than forty thousand of them. A computer manages that, but not for a large map with thousands of squares on each side.</p>
<p>It is much quicker if you go through the room row by row and ask only one thing on every square. How far is it upwards to the next pillar?</p>
<p>The same question comes up when you look for free space on a building site, for an empty place on a screen or for a flaw-free piece in a sheet of glass.</p>
<p>I like it because a question about an area turns into one about a row of numbers.</p>

<h3 id="a-histogram-per-row">A Room with Three Pillars</h3>
<p>The room is five squares wide and four deep. The pillars stand where you see an ×:</p>
<table class="steps">
<tbody>
<tr><td></td><td></td><td>×</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>×</td></tr>
<tr><td>×</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td></tr>
</tbody>
</table>
<p>Go to the first row. For every square count how many free squares there are above it, together with itself. In the first row that is 1 or 0. Then the second row, and so on. You needn't count anew each time. <b>If the square is free, add one. If there is a pillar, start again at 0.</b></p>
<table class="steps">
<thead><tr><th>row</th><th colspan="5">free squares upwards</th><th>largest carpet on this row</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>1</td><td>1</td><td>2</td></tr>
<tr><td>2</td><td>2</td><td>2</td><td>1</td><td>2</td><td>0</td><td>4</td></tr>
<tr><td>3</td><td>0</td><td>3</td><td>2</td><td>3</td><td>1</td><td>6</td></tr>
<tr><td>4</td><td>1</td><td>4</td><td>3</td><td>4</td><td>2</td><td class="result">9</td></tr>
</tbody>
</table>
<p>Look at the last row. The numbers are like towers that stand side by side, 1, 4, 3, 4 and 2 squares high. A carpet that ends on this row has to fit into the towers. The three in the middle are all at least three high, so three by three squares fit. That makes nine:</p>
<img src="img/grid.svg" alt="the room with three grey pillars; from the last row five blue towers go up, 1, 4, 3, 4 and 2 squares high, and an orange square of three by three lies across the three in the middle"/>
<p>Every carpet ends on some row. When its turn comes, you find it. So the largest of the four results is the answer.</p>

<h3 id="the-towers">What Fits Into the Towers?</h3>
<p>For each tower you ask how far a carpet of just its height can reach to the left and to the right. It goes on until a lower tower comes. For the tower with height 3 there is a 1 on the left and a 2 on the right. So it is three wide.</p>
<p>You needn't look around separately for each of them. One walk from left to right is enough. Each tower waits in a queue until a lower one comes, and then it knows its answer. That is the same trick as for <a href="../largest-rectangle/index.html">a banner across a row of houses</a>, and there it is explained step by step.</p>
<p>So for each row there are two short walks. One brings the heights up to date, and the other finds the largest carpet. In all you look at every square twice, and that is it.</p>

<h3 id="three-questions">Two More Questions</h3>
<p>Once you have the towers, they also answer others:</p>
<ul>
<li><b>What is the largest square?</b> For each tower take the smaller of height and width. In our room that is three, so this time the largest carpet is a square as well.</li>
<li><b>How many carpets are there at all?</b> Count them by their lower right corner. Take the third row with the heights 0, 3, 2, 3 and 1. In the second column three carpets end, one for each height. In the third column a carpet can start in two places and be up to two high, so four. In the fourth one there are three narrow ones, and all four from before can be made one square wider. That makes seven.</li>
</ul>
<p>There are 71 in our room. Nobody has to draw them.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about the room and what you want to find:</p>
<ul>
<li><b>The largest rectangle without a single pillar.</b> Take this.</li>
<li><b>Only the largest square.</b> Then there is an even shorter way. Each square looks at its neighbours above, on the left and between them, takes the smallest number and adds one.</li>
<li><b>How many pillars are there in this piece?</b> If you ask that often, prepare <a href="../prefix-sums/index.html">sums from the corner</a>.</li>
<li><b>Every square has a value, and you look for the most valuable piece.</b> See <a href="../maximum-subarray/index.html">the best stretch in a row of numbers</a>. It can be done for areas too, but it takes longer.</li>
<li><b>A huge room with a few pillars.</b> Then don't go square by square. Only the edges of the pillars matter.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Start again at 0.</b> A pillar doesn't make a tower one lower. It takes it away completely.</p>
<p><b>Don't take only the highest tower.</b> A low and wide one often gives more. In our last row the two highest have four squares each, and the lower one between them wins.</p>
<p><b>Go through the wide side.</b> You only have to remember one row. So let the rows be the short side if memory is scarce.</p>
<p><b>A carpet at an angle</b> isn't found that way. All sides are along the walls.</p>
<p>In books this is the largest rectangle in a 0/1 matrix, and the towers are called a histogram. It is a favourite question in job interviews.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>largest_carpet(room) {
  up <- 0 for each column
  best <- 0
  for each row of the room {
    for each column c {
      if square c is free: up[c] <- up[c] + 1
      else: up[c] <- 0             # a pillar
    }
    waiting <- empty pile
    for each column c, and one more with height -1 {
      while top of waiting is at least up[c] high {
        t <- take the top off
        first <- the column after the new top
        best <- max(best, up[t] * (c - first))
      }
      put c on top of waiting
    }
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the room from above. Step through it row by row. The blue towers show how far it is up to the next pillar, and the largest carpet on this row is orange. Click a square to put a pillar there or take it away. Can you spoil the large carpet with one pillar? Below, trying every rectangle races against this way.</p>
'''
demo_js = ESC + r'''

const HM_CODE = ['free square: tower grows by one, pillar: back to 0', 'which carpet fits into the towers of this row?', 'take the largest one of all rows'];
let hmPlayer = null, hmG = [];
function hmDraw(f) {
    const R = hmG.length, Cn = hmG[0].length, S = Cn < 8 ? 40 : 26, L = 10, T = 10;
    let svg = '<svg id="hmsvg" viewBox="0 0 ' + (L + Cn * S + 10) + ' ' + (T + R * S + 10) + '" width="' + (L + Cn * S + 10) + '" style="max-width: 100%; cursor: pointer;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the grid; click a cell to flip it">';
    hmG.forEach((row, r) => row.forEach((v, c) => svg += '<rect data-r="' + r + '" data-c="' + c + '" x="' + (L + c * S) + '" y="' + (T + r * S) + '" width="' + S + '" height="' + S + '" fill="' + (v ? 'white' : '#777777') + '" fill-opacity="' + (r <= f.r ? 1 : 0.55) + '" stroke="#999999" stroke-width="0.7"/>'));
    if (f.r >= 0) {
        f.h.forEach((v, c) => { if (v) svg += '<rect x="' + (L + c * S + 4) + '" y="' + (T + (f.r + 1 - v) * S + 3) + '" width="' + (S - 8) + '" height="' + (v * S - 6) + '" fill="#dde6ff" fill-opacity="0.6" stroke="blue" stroke-width="1.3" pointer-events="none"/>'; });
        svg += '<line x1="' + (L - 4) + '" y1="' + (T + (f.r + 1) * S) + '" x2="' + (L + Cn * S + 4) + '" y2="' + (T + (f.r + 1) * S) + '" stroke="blue" stroke-width="2"/>';
    }
    const b = f.rect;
    if (b && b.area) svg += '<rect x="' + (L + b.left * S + 1) + '" y="' + (T + b.top * S + 1) + '" width="' + ((b.right - b.left) * S - 2) + '" height="' + ((b.bottom - b.top) * S - 2) + '" fill="none" stroke="darkorange" stroke-width="3" pointer-events="none"/>';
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
        frames.push({ line: 1, r, h: h.slice(), rect, note: 'Row ' + (r + 1) + ': the towers are ' + h.join(', ') + ' high. ' + (b.area ? 'The largest carpet here covers ' + b.area + (b.area === 1 ? ' square' : ' squares') + ', and ' + here + (here === 1 ? ' carpet ends' : ' carpets end') + ' on this row.' : 'There is no room for a carpet here.') });
    });
    const sq = largestOnesSquare(hmG);
    frames.unshift({ line: 0, r: -1, h: [], rect: null, note: 'A room with ' + R + ' rows of ' + hmG[0].length + ' squares. Which is the largest carpet?' });
    frames.push({ line: 2, r: R - 1, h: frames[frames.length - 1].h, rect: best, note: 'The largest carpet covers ' + best.area + ' squares, and the largest square one is ' + sq + ' by ' + sq + '. In all there are ' + total + ' carpets.' });
    if (!hmPlayer) {
        hmPlayer = new Player(document.getElementById('hmplayer'), { code: HM_CODE, frames: [], draw: hmDraw });
        document.getElementById('hmplayer').addEventListener('click', ev => { const t = ev.target; if (t.dataset && t.dataset.r !== undefined) { hmG[+t.dataset.r][+t.dataset.c] ^= 1; hmRun(); } });
    }
    hmPlayer.load(frames);
    hmPlayer.go(1e9);
}
function hmRandom() { const p = 0.7 + Math.random() * 0.2; hmG = Array.from({ length: 10 }, () => Array.from({ length: 14 }, () => +(Math.random() < p))); hmRun(); }
function hmRoom() { hmG = ['11011', '11110', '01111', '11111'].map(r => [...r].map(Number)); hmRun(); }
function hmGrowth() {
    growthChart(document.getElementById('hmgrowth'), { sizes: [40, 80, 160],
        make: n => Array.from({ length: n }, () => Array.from({ length: n }, () => +(Math.random() < 0.9))),
        methods: [{ name: 'row by row', run: g => countOnesRectangles(g), order: n => n * n },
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
  <button onClick="hmRoom()">The room from above</button>
  <button onClick="hmRandom()">A larger room</button>
  <div id="hmplayer"></div>
  <div id="hmgrowth"></div>
</div>'''
further = [
 '<li><a href="../largest-rectangle/index.html">Largest Rectangle in a Histogram</a> - the stack on one histogram, step by step.</li>',
 '<li><a href="../monotonic-queue/index.html">Monotonic Queue</a> - the same discarding of useless values, over a sliding window.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - another sweep that turns a 2D question into 1D ones.</li>',
]
page('histogram-method/index.html', 'Histogram Method', body, 'cores/histogram-method.js', demo_js, demo_html, 'hmRoom(); hmGrowth();', further)
