import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A thousand dollars for whoever solves this: fifteen tiles in a frame,
all in order except that $14$ and $15$ have changed places. Slide them
back. People are said to have lost sleep over it. The prize was safe,
because it can't be done, and a little counting shows it.</p>
<p>This post describes how to tell whether a position of the 15 puzzle can
be solved, without searching. The puzzle has fifteen numbered tiles
and one gap in a $4 \times 4$ frame, and a move slides a tile into the
gap. Of the $16!$ ways to arrange it, about $2 \times 10^{13}$, exactly
half can be put in order and half cannot, and a parity count decides
which in $O(n^2)$ time (or $O(n \log n)$ with a merge sort count).</p>
<p>In 1880
a craze swept America and Europe, and Sam Loyd later claimed to have
offered that prize. Johnson and Story had already proved in 1879 that it is impossible. The
same argument applies to any sliding puzzle and to Rubik's cube style
puzzles, and solvers check it before starting an expensive search.</p>
<p>I like
it because one swap turns a puzzle into an impossible one, and parity
says why.</p>

<h3 id="parity">Parity</h3>
<p>Read the tiles row by row, skipping the gap, and count the
<em>inversions</em>: pairs of tiles in the wrong order. The solved board
has none. Sliding a tile left or right does not change the reading order,
so it keeps the count. Sliding a tile up or down moves it past the
$w - 1$ other tiles between its old and new place in the reading order,
changing the count by an odd or even amount depending on the width $w$:
</p>
<ul>
<li><b>Odd width</b> ($3 \times 3$, the 8 puzzle): $w - 1$ is even, so every
move keeps the parity of the inversions. Solvable exactly when the count
is even.</li>
<li><b>Even width</b> ($4 \times 4$): $w - 1$ is odd, so a vertical move flips the
parity, and it also moves the gap one row. The sum of the inversions and
the gap's row, counted from the bottom starting at $1$, keeps its parity.
The solved board has $0 + 1$, odd, so a position is solvable exactly
when that sum is odd.</li>
</ul>
<p>That shows a position failing the test cannot be solved. That every
position passing it can be solved takes more work: one shows that
$3$-cycles of tiles can be made by moves, and $3$-cycles generate all even
permutations. The tests check the rule against breadth-first search over
every position of the $2 \times 2$, $2 \times 3$, $3 \times 2$ and
$3 \times 3$ boards.</p>
<img src="img/boards.svg" alt="the solved 15 puzzle with 0 inversions and the gap in the bottom row, solvable; and Loyd's position with 14 and 15 swapped, 1 inversion and the gap in the bottom row, unsolvable" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>solvable(tiles, w) {                     # tiles row by row, 0 = gap
  inv <- number of pairs i < j with tiles[i] > tiles[j], both nonzero
  if w is odd: return inv is even
  row <- the gap's row counted from the bottom, starting at 1
  return inv + row is odd
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Play: click a tile next to the gap to slide it. The test is recomputed
after every move and never changes. Swap two tiles by hand to make the
puzzle impossible, or shuffle to get a random position of either kind.</p>
'''
demo_js = ESC + r'''

let fpT = [], fpW = 4, fpSel = -1, fpMoves = 0;
function fpDraw() {
    const w = fpW, h = fpT.length / w, S = Math.min(70, Math.floor(300 / Math.max(w, h)));
    let svg = '<svg viewBox="0 0 ' + (w * S + 12) + ' ' + (h * S + 12) + '" width="' + (w * S + 12) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the puzzle; click a tile next to the gap">';
    svg += '<rect x="2" y="2" width="' + (w * S + 8) + '" height="' + (h * S + 8) + '" fill="none" stroke="black" stroke-width="2"/>';
    fpT.forEach((v, i) => { if (!v) return; const r = Math.floor(i / w), c = i % w, sel = i === fpSel; svg += '<rect data-i="' + i + '" x="' + (7 + c * S) + '" y="' + (7 + r * S) + '" width="' + (S - 4) + '" height="' + (S - 4) + '" fill="' + (sel ? '#dde6ff' : '#eeeeee') + '" stroke="' + (sel ? 'blue' : 'black') + '" style="cursor: pointer;"/><text x="' + (5 + c * S + S / 2) + '" y="' + (5 + r * S + S / 2 + 7) + '" text-anchor="middle" font-size="' + Math.floor(S / 2.8) + '" pointer-events="none">' + v + '</text>'; });
    document.getElementById('fpfig').innerHTML = svg + '</svg>';
    const inv = inversions(fpT), row = h - Math.floor(fpT.indexOf(0) / w), ok = solvable(fpT, w), done = fpT.every((v, i) => v === (i === fpT.length - 1 ? 0 : i + 1));
    document.getElementById('fpnote').textContent = (done ? 'Solved! ' : '') + fpMoves + (fpMoves === 1 ? ' move. ' : ' moves. ') + inv + (inv === 1 ? ' inversion' : ' inversions') + (w % 2 ? '' : ' + gap in row ' + row + ' from the bottom = ' + (inv + row)) + ': ' + (ok ? 'solvable.' : 'unsolvable; no sequence of moves can put it in order.');
}
function fpClick(ev) {
    const t = ev.target; if (!t.dataset || t.dataset.i === undefined) return;
    const i = +t.dataset.i, z = fpT.indexOf(0), w = fpW;
    if (document.getElementById('fpswap').checked) {             // swap mode: pick two tiles
        if (fpSel < 0) { fpSel = i; fpDraw(); return; }
        [fpT[fpSel], fpT[i]] = [fpT[i], fpT[fpSel]]; fpSel = -1; fpDraw(); return;
    }
    if (Math.abs(Math.floor(i / w) - Math.floor(z / w)) + Math.abs(i % w - z % w) !== 1) return;
    fpT[z] = fpT[i]; fpT[i] = 0; fpMoves++; fpDraw();
}
function fpNew(kind) {
    fpW = +document.getElementById('fpw').value; const h = fpW;
    fpT = randomSolvable(fpW, h);
    if (kind === 'impossible') { const a = fpT.findIndex(x => x), b = fpT.findIndex((x, i) => x && i > a); [fpT[a], fpT[b]] = [fpT[b], fpT[a]]; }
    if (kind === 'loyd') { fpT = goal(fpW, h); const n = fpT.length; [fpT[n - 3], fpT[n - 2]] = [fpT[n - 2], fpT[n - 3]]; }
    fpMoves = 0; fpSel = -1; fpDraw();
}
function fpInit() { document.getElementById('fpfig').addEventListener('click', fpClick); fpNew('loyd'); }
'''
demo_html = r'''
<div id="demo">
  <label>size <select id="fpw" onchange="fpNew('random')"><option value="3">3 x 3</option><option value="4" selected>4 x 4</option><option value="5">5 x 5</option></select></label>
  <button onClick="fpNew('random')">Shuffle (solvable)</button>
  <button onClick="fpNew('impossible')">Shuffle (impossible)</button>
  <button onClick="fpNew('loyd')">Loyd's 14-15</button>
  <label><input type="checkbox" id="fpswap" /> swap two tiles by hand</label>
  <div id="fpfig"></div>
  <p id="fpnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/2369492">Notes on the "15" Puzzle</a> - Johnson and Story (1879), the proof.</li>',
 '<li><a href="../a-star/index.html">A* Search</a> - the search usually used to solve a solvable position, with the Manhattan distance as its estimate.</li>',
 '<li><a href="../counting-inversions/index.html">Counting Inversions</a> - the inversion count in O(n log n).</li>',
]
page('fifteen-puzzle/index.html', 'Which 15 Puzzles Can Be Solved', body, 'cores/fifteen-puzzle.js', demo_js, demo_html, 'fpInit();', further)
