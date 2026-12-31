import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A thousand dollars for whoever solves this. Fifteen tiles lie in a frame, all in order, only $14$ and $15$ have changed places. Slide them back.</p>
<p>In 1880 half of America tried. People are said to have lost sleep over it. The prize was safe, because it can't be done.</p>
<p>How can anyone know that? There are ten trillion positions that you can reach, and nobody has looked at all of them. You don't have to. It is enough to count one small thing that no move can change.</p>
<p>Programs that solve such puzzles count it first. Otherwise they might search for ever for something that doesn't exist. William Johnson and William Story published the proof in 1879, just before the craze began.</p>
<p>I like it because a few minutes of counting settle what years of sliding could not.</p>

<h3 id="three-moves">Three Moves</h3>
<p>Take the solved board, with the gap at the bottom right. Read the tiles row by row and leave out the gap. Now count how many pairs are in the wrong order, the larger one before the smaller one. At the beginning there are none.</p>
<p>Then make three moves and count again after each:</p>
<table class="steps">
<thead><tr><th>move</th><th>last tiles, read in order</th><th>wrong pairs</th><th>row of the gap</th><th>sum</th></tr></thead>
<tbody>
<tr><td></td><td>9 10 11 12 13 14 15</td><td>0</td><td>1</td><td class="result">1</td></tr>
<tr><td>12 down</td><td>9 10 11 13 14 15 12</td><td>3</td><td>2</td><td class="result">5</td></tr>
<tr><td>11 right</td><td>9 10 11 13 14 15 12</td><td>3</td><td>2</td><td class="result">5</td></tr>
<tr><td>15 up</td><td>9 10 15 11 13 14 12</td><td>6</td><td>1</td><td class="result">7</td></tr>
</tbody>
</table>
<p>The rows are counted from below. Look at the last column. $1$, $5$, $5$, $7$. <b>The sum is always odd.</b></p>
<p>And in the puzzle with the prize? One pair is wrong, $15$ before $14$. The gap is in row $1$. The sum is $2$, and that is even. No move leads from even to odd, so nobody can ever solve it.</p>
<img src="img/boards.svg" alt="on the left the solved board, with no wrong pair and the sum 1, which is odd; on the right the puzzle with the prize, where 15 comes before 14, with the sum 2, which is even"/>

<h3 id="parity">Why the Sum Stays Odd</h3>
<p><b>A tile moves sideways.</b> Read row by row, nothing changes, because only the gap has moved. The gap stays in its row. So the sum stays the same.</p>
<p><b>A tile moves up or down.</b> In the order of reading it jumps over three other tiles. When the $12$ went down, these were $13$, $14$ and $15$. With each of the three, a right pair becomes wrong or a wrong one becomes right. So the count changes by an odd number, such as $3$ or $1$. The gap also changes its row by one. Odd plus odd is even, so the sum goes up or down by an even number.</p>
<p>That is all. Every move changes the sum by an even number or not at all.</p>
<p><b>What about the others?</b> Exactly half of all positions have an odd sum. All of them can be solved. To prove that takes a bit longer. You show that you can move any three tiles round in a circle, and with that you can reach every one of them.</p>

<h3 id="other-sizes">Other Sizes</h3>
<p>On a board with three columns a tile jumps over two others when it moves up or down. Then the count of wrong pairs changes by an even number, and you don't need the row of the gap. So the rule depends on the width:</p>
<table class="steps words">
<thead><tr><th>width</th><th>look at</th><th>can be solved if it is</th></tr></thead>
<tbody>
<tr><td>3, 5, 7</td><td>wrong pairs</td><td>even</td></tr>
<tr><td>2, 4, 6</td><td>wrong pairs plus row of the gap</td><td>odd</td></tr>
</tbody>
</table>
<p>We let a computer visit every position of all boards up to $3 \times 3$. The rule was right each time.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p><b>To check before you search.</b> A program that looks for the shortest solution of a random board, for example with <a href="../a-star/index.html">A*</a>, would run for ever on half of them. The count takes no time at all.</p>
<p><b>To make puzzles.</b> If you mix the tiles at random, half of your puzzles are impossible. Count, and if it is wrong, swap any two tiles. Then it can be solved.</p>
<p><b>For other puzzles.</b> Take a Rubik's cube apart and put it together at random. Only one time in twelve can it be solved. If a friend turns one single corner by hand, you will never finish it.</p>
<p><b>The idea itself.</b> To show that something is impossible, find a thing that no step can change. Then compare the beginning with the end. If they differ, you can stop trying.</p>
<p>In books a wrong pair is called an inversion, and whether a number is even or odd is its parity. How to count inversions quickly in long lists is in <a href="../counting-inversions/index.html">Counting Inversions</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>can_be_solved(tiles, width) {
  # tiles row by row, 0 is the gap
  wrong <- 0
  for each pair with a before b, both not 0:
    if a > b: wrong <- wrong + 1
  if width is odd:
    return wrong is even
  row <- the row of the gap, counted from below
  return wrong + row is odd
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click a tile next to the gap to slide it. Watch the sum while you play. It jumps up and down, but it never goes from odd to even. Then take two tiles out by hand, swap them, and it does.</p>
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
    document.getElementById('fpnote').textContent = (done ? 'Solved! ' : '') + fpMoves + (fpMoves === 1 ? ' move. ' : ' moves. ') + inv + (inv === 1 ? ' wrong pair' : ' wrong pairs') + (w % 2 ? '' : ' + row ' + row + ' of the gap = ' + (inv + row)) + ', and that is ' + ((w % 2 ? inv : inv + row) % 2 ? 'odd' : 'even') + '. ' + (ok ? 'It can be solved.' : 'It can never be solved.');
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
  <button onClick="fpNew('random')">Mix</button>
  <button onClick="fpNew('impossible')">Mix, but impossible</button>
  <button onClick="fpNew('loyd')">The one with the prize</button>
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
