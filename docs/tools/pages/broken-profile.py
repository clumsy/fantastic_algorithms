import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In how many ways can $32$ dominoes cover a chessboard? In
$12{,}988{,}816$. Nobody wants to list them. But fill the board square by
square, and at any moment only eight yes-or-no answers matter for what can
still happen.</p>
<p>This is broken profile dynamic programming, a way to
count or optimise over the ways of filling a grid when choices in one
cell constrain its neighbours. The classic case is counting the
tilings of a $w \times h$ board with $1 \times 2$ dominoes. Trying every tiling is hopeless, and a DP over whole
rows has $2^w$ states per row and $2^w$ transitions each, $O(h \cdot 4^w)$.
Going one cell at a time keeps a "broken" profile that is part current row,
part next row, with only two transitions per state: $O(w h \, 2^w)$.</p>
<p>The same idea counts placements of non-attacking kings, colourings of a
grid with local rules, and paths through a grid, and it is the
transfer-matrix method of statistical physics in disguise; Kasteleyn and
Temperley and Fisher counted domino tilings exactly in 1961.</p>
<p>I like it
because it shows how little of a half-filled board the future actually
depends on.</p>

<h3 id="the-profile">The Profile</h3>
<p>Fill the board cell by cell in row order. When the cell at
$(x, y)$ comes up, everything before it is decided and everything from it
on is open, except that vertical dominoes placed in the previous row may
stick into the cells from $(x, y)$ to $(x - 1, y + 1)$. Those $w$ cells,
one per column, are the <em>profile</em>: a $w$-bit mask saying which of them
are already covered. The rest of the board, however it was filled, does
not matter to the future. So the DP state is (cell, mask), and the value
is the number of ways to reach it.</p>
<p>At each cell there are three cases. If the profile says it is already
covered, clear its bit and move on. Otherwise place a vertical domino,
which covers it and the cell below and sets this column's bit for the
next row, or a horizontal one, if the next cell in the row exists and is
not covered either, which sets the next column's bit. After the last cell
the profile must be empty. Holes in the board are cells that must be left
alone.</p>
<p>Take a $2 \times 2$ board. The first cell gets a vertical domino or a
horizontal one. If it is vertical, the second cell needs a vertical one
too. So after the top row the profile is either "both covered" or "none
covered", with one way each. In the bottom row the first case has nothing
left to do, and the second takes one more horizontal domino. Both end with
an empty profile, which makes two tilings.</p>
<img src="img/profile.svg" alt="left: a 6 by 6 board filled up to a red cell in the fourth row; cells already covered by vertical dominoes from above are blue, and the profile of the next six cells is 100110; right: a complete random domino tiling of the 6 by 6 board" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="counts">Counts</h3>
<p>The tests check every board up to $6 \times 7$, with and without holes,
against a brute-force search that places dominoes one at a time. The
$6 \times 6$ board has $6728$ tilings, the $8 \times 8$ board
$12{,}988{,}816$ and the $10 \times 10$ board $258{,}584{,}046{,}368$,
which is also what Kasteleyn's product formula
$\prod_{j, k} \left(4\cos^2\frac{\pi j}{m + 1} + 4\cos^2\frac{\pi k}{n + 1}\right)$
gives. The formula only covers rectangles; the DP handles any board shape
and other local rules. Its cost is exponential only in the width, so it
should run along the longer side: a $7 \times 10$ board costs $2^7$
profiles per cell when processed with width $7$, and $2^{10}$ the other
way round, for the same $53{,}175{,}517$ tilings. The counts also give uniform random tilings: count
the completions from every state, then choose each domino with
probability proportional to the tilings it allows, which is how the demo
draws its tilings.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>tilings(w, h) {
  dp <- { 0: 1 }                                   # profile mask -> number of ways
  for each cell (x, y) in row order {
    next <- {}
    for (mask, ways) in dp {
      if bit x of mask: next[mask without bit x] += ways          # covered from above
      else {
        if y + 1 < h: next[mask with bit x] += ways                 # vertical domino
        if x + 1 < w and not bit x + 1: next[mask with bit x + 1] += ways   # horizontal domino
      }
    }
    dp <- next
  }
  return dp[0]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a board size and click cells to cut holes in it. The demo counts
the tilings with the DP and draws one of them chosen uniformly at random
(boards with holes get a count only).</p>
'''
demo_js = ESC + r'''

let bpHoles = new Set();
function bpRun() {
    const [w, h] = document.getElementById('bps').value.split('x').map(Number), S = Math.min(36, Math.floor(400 / Math.max(w, h)));
    const count = dominoTilings(w, h, bpHoles), T = !bpHoles.size && count > 0n && w * h <= 400 ? sampleTiling(w, h) : null;
    let svg = '<svg viewBox="0 0 ' + (w * S + 20) + ' ' + (h * S + 20) + '" width="' + (w * S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the board; click a cell to cut or fill a hole">';
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) svg += '<rect data-c="' + (y * w + x) + '" x="' + (10 + x * S) + '" y="' + (10 + y * S) + '" width="' + S + '" height="' + S + '" fill="' + (bpHoles.has(y * w + x) ? 'black' : 'white') + '" stroke="#999999" stroke-width="0.6" style="cursor: pointer;"/>';
    if (T) {
        const seen = new Set();
        for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
            const id = T[y][x]; if (seen.has(id)) continue; seen.add(id);
            const horiz = x + 1 < w && T[y][x + 1] === id;
            svg += '<rect x="' + (12 + x * S) + '" y="' + (12 + y * S) + '" width="' + ((horiz ? 2 : 1) * S - 4) + '" height="' + ((horiz ? 1 : 2) * S - 4) + '" fill="' + (horiz ? '#dde6ff' : '#eeeeee') + '" stroke="black" stroke-width="1.2" pointer-events="none"/>';
        }
    }
    document.getElementById('bpfig').innerHTML = svg + '</svg>';
    document.getElementById('bpnote').textContent = w + ' x ' + h + (bpHoles.size ? ' with ' + bpHoles.size + ' hole' + (bpHoles.size > 1 ? 's' : '') : '') + ': ' + count.toLocaleString('en') + ' domino tilings' + (T ? '; one chosen uniformly at random' : '') + '.';
}
function bpClick(ev) { const t = ev.target; if (!t.dataset || t.dataset.c === undefined) return; const c = +t.dataset.c; if (bpHoles.has(c)) bpHoles.delete(c); else bpHoles.add(c); bpRun(); }
function bpInit() { document.getElementById('bpfig').addEventListener('click', bpClick); bpRun(); }
function bpGrowth() {
    growthChart(document.getElementById('bpgrowth'), { sizes: [8, 12, 16],
        make: h => h,
        methods: [{ name: 'broken profile DP', run: h => dominoTilings(4, h), order: h => h },
                  { name: 'place dominoes one by one', run: h => { const w = 4, g = new Uint8Array(w * h); const go = i => { while (i < w * h && g[i]) i++; if (i === w * h) return 1; let c = 0; const x = i % w; if (x + 1 < w && !g[i + 1]) { g[i] = g[i + 1] = 1; c += go(i + 2); g[i] = g[i + 1] = 0; } if (i + w < w * h) { g[i] = g[i + w] = 1; c += go(i + 1); g[i] = g[i + w] = 0; } return c; }; return BigInt(go(0)); }, order: h => 2.9 ** h }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>board <select id="bps" onchange="bpHoles.clear(); bpRun()"><option value="4x4">4 x 4</option><option value="6x6">6 x 6</option><option value="8x8" selected>8 x 8</option><option value="10x7">10 x 7</option><option value="12x12">12 x 12</option></select></label>
  <button onClick="bpRun()">Another tiling</button>
  <button onClick="bpHoles.clear(); bpRun()">No holes</button>
  <div id="bpfig"></div>
  <p id="bpnote"></p>
  <p>The growth chart counts the tilings of boards $4$ wide and $8$, $12$ and $16$ tall with the DP and by placing dominoes one at a time. The number of tilings, and so the work of listing them, grows about $2.9$ times per row, while the DP does $O(2^4)$ work per cell.</p>
  <div id="bpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0031-8914(61)90063-5">The Statistics of Dimers on a Lattice</a> - Kasteleyn (1961), the product formula.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/14786436108243366">Dimer Problem in Statistical Mechanics - an Exact Result</a> - Temperley and Fisher (1961).</li>',
]
page('broken-profile/index.html', 'Broken Profile DP and Domino Tilings', body, 'cores/broken-profile.js', demo_js, demo_html, 'bpInit(); bpGrowth();', further)
