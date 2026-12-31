import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to tile a kitchen floor. The tiles are twice as long as wide, and you may lay them lengthwise or crosswise. How many patterns are there?</p>
<p>For a small floor you can draw them all. But for a floor the size of a chessboard there are $12{,}988{,}816$. Nobody draws those. And still a computer counts them in a few thousandths of a second, without laying out a single one.</p>
<p>The trick is to lay the floor from top to bottom and to ask at each point, what of all this will matter later? It is astonishingly little. Only the tiles that stick out into the next row.</p>
<p>In the same way you can count how many kings fit on a chessboard without touching, or how many ways lead through a town. Physicists count how molecules lie on a surface with it.</p>
<p>I like it because you may forget almost everything.</p>

<h3 id="the-profile">Three Wide, Four Long</h3>
<p>Take a floor three squares wide and four long. In the first row you have three choices. All three tiles go downwards. Or two squares get a tile across, and the tile on the right goes downwards. Or the other way round:</p>
<img src="img/profile.svg" alt="three floors, three wide and four long, with only the first row laid; in the first all three tiles stick out into the second row, in the second only the right one, in the third only the left one; what sticks out is blue"/>
<p>For the next row it only matters which squares are covered already. In the picture those are the blue ones. How the rest above looks makes no difference. So write down for each blue pattern in how many ways you can get there. A black square means "covered already":</p>
<table class="steps">
<thead><tr><th>what sticks out</th><th>row 1</th><th>row 2</th><th>row 3</th><th>row 4</th></tr></thead>
<tbody>
<tr><td>□ □ □</td><td></td><td>3</td><td></td><td class="result">11</td></tr>
<tr><td>■ ■ ■</td><td>1</td><td></td><td>3</td><td></td></tr>
<tr><td>□ □ ■</td><td>1</td><td></td><td>4</td><td></td></tr>
<tr><td>■ □ □</td><td>1</td><td></td><td>4</td><td></td></tr>
<tr><td>■ ■ □</td><td></td><td>1</td><td></td><td></td></tr>
<tr><td>□ ■ ■</td><td></td><td>1</td><td></td><td></td></tr>
</tbody>
</table>
<p>Let us check one number. After row 3, how do you get □ □ ■? If nothing stuck out after row 2, lay one tile across and one downwards. For that there were $3$ ways. If the first two squares were covered, lay one tile downwards on the right. For that there was $1$. Together that makes $4$.</p>
<p>In the last row nothing may stick out, because there the floor ends. So there are $11$ patterns. <b>Ways that leave the same squares open are counted together from then on.</b></p>

<h3 id="square-by-square">Even Better, Square by Square</h3>
<p>With a chessboard a whole row at once is awkward. There are very many ways to fill eight squares. So don't go row by row but square by square. Then there are only three cases:</p>
<ul>
<li>The square is covered already. Go on to the next.</li>
<li>Lay a tile downwards. It sticks out into the next row.</li>
<li>Lay a tile across, if the square to the right is still free.</li>
</ul>
<p>Now the border between done and open has a step in it. On the left it is already in the next row, on the right not yet. But you still have to remember only one yes or no for each column. With eight columns that makes $256$ possible notes at most, at every square.</p>

<h3 id="counts">How Large Does It Get?</h3>
<p>For each floor I compared the number with laying the tiles one by one, up to six by seven squares. It was right every time. Larger ones only work with the notes:</p>
<table class="steps">
<thead><tr><th>floor</th><th>patterns</th></tr></thead>
<tbody>
<tr><td>3 × 4</td><td>11</td></tr>
<tr><td>6 × 6</td><td>6,728</td></tr>
<tr><td>8 × 8</td><td>12,988,816</td></tr>
<tr><td>10 × 10</td><td class="result">258,584,046,368</td></tr>
</tbody>
</table>
<p>With the notes you can also lay a random floor in which every pattern has the same chance. At each square you know how many patterns each choice still leaves. Draw lots with these numbers. That is how the picture in the demo is made.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how wide the floor is, and on what is being laid:</p>
<ul>
<li><b>One side has fewer than about twenty squares.</b> Take this, and go along the longer side.</li>
<li><b>A plain rectangle, only two-square tiles, but very large.</b> Then there is a formula, or a <a href="../matrix-tree/index.html">determinant</a>, which also works with holes.</li>
<li><b>One pattern is enough,</b> or you want to know whether there is any at all. Colour the squares like a chessboard and look for <a href="../hopcroft-karp/index.html">pairs</a>.</li>
<li><b>Pieces of many different shapes.</b> See <a href="../dancing-links/index.html">trying out and taking back</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Go along the longer side.</b> A floor of $7 \times 10$ needs $128$ notes at each square if you take $7$ as the width, and $1{,}024$ the other way round. The result is the same.</p>
<p><b>Both sides odd.</b> Then one square is always left over, and the answer is zero.</p>
<p><b>Start each square with new notes.</b> If you add to the old ones, you count some ways twice.</p>
<p><b>Very large numbers.</b> From about $10 \times 12$ on, normal numbers in a computer are too small. Then you need a kind that can grow.</p>
<p>In 1961 Piet Kasteleyn, and Michael Fisher with Harold Temperley, found the formula for rectangles. In books counting square by square is called broken profile, because of the step in the border.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>patterns(width, length) {
  ways <- { nothing covered: 1 }
  for each square (x, y), row by row {
    next <- empty
    for each note and its number n in ways {
      if the note says x is covered
        next[note without x] += n
      else {
        if there is a row below
          next[note with x] += n         # downwards
        if x + 1 is there and not covered
          next[note with x + 1] += n     # across
      }
    }
    ways <- next
  }
  return ways[nothing covered]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a floor and look at a random pattern. If you click on a square, a pillar stands there, and no tile may lie on it. Then only the number is shown. Put one pillar into a corner. How many patterns are left, and why?</p>
'''
demo_js = ESC + r'''

let bpHoles = new Set();
function bpRun() {
    const [w, h] = document.getElementById('bps').value.split('x').map(Number), S = Math.min(36, Math.floor(400 / Math.max(w, h)));
    const count = dominoTilings(w, h, bpHoles), T = !bpHoles.size && count > 0n && w * h <= 400 ? sampleTiling(w, h) : null;
    let svg = '<svg viewBox="0 0 ' + (w * S + 20) + ' ' + (h * S + 20) + '" width="' + (w * S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the floor; click a square to put a pillar there or take it away">';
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
    document.getElementById('bpnote').textContent = 'A floor of ' + w + ' × ' + h + (bpHoles.size ? ' with ' + bpHoles.size + ' pillar' + (bpHoles.size > 1 ? 's' : '') : '') + ' has ' + count.toLocaleString('en') + ' pattern' + (count === 1n ? '' : 's') + '.' + (T ? ' This is a random one of them.' : '');
}
function bpClick(ev) { const t = ev.target; if (!t.dataset || t.dataset.c === undefined) return; const c = +t.dataset.c; if (bpHoles.has(c)) bpHoles.delete(c); else bpHoles.add(c); bpRun(); }
function bpInit() { document.getElementById('bpfig').addEventListener('click', bpClick); bpRun(); }
function bpGrowth() {
    growthChart(document.getElementById('bpgrowth'), { sizes: [8, 12, 16],
        make: h => h,
        methods: [{ name: 'with notes', run: h => dominoTilings(4, h), order: h => h },
                  { name: 'laying every pattern', run: h => { const w = 4, g = new Uint8Array(w * h); const go = i => { while (i < w * h && g[i]) i++; if (i === w * h) return 1; let c = 0; const x = i % w; if (x + 1 < w && !g[i + 1]) { g[i] = g[i + 1] = 1; c += go(i + 2); g[i] = g[i + 1] = 0; } if (i + w < w * h) { g[i] = g[i + w] = 1; c += go(i + 1); g[i] = g[i + w] = 0; } return c; }; return BigInt(go(0)); }, order: h => 2.9 ** h }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>floor <select id="bps" onchange="bpHoles.clear(); bpRun()"><option value="3x4">3 x 4</option><option value="4x4">4 x 4</option><option value="6x6">6 x 6</option><option value="8x8" selected>8 x 8</option><option value="10x7">10 x 7</option><option value="12x12">12 x 12</option></select></label>
  <button onClick="bpRun()">Another pattern</button>
  <button onClick="bpHoles.clear(); bpRun()">No pillars</button>
  <div id="bpfig"></div>
  <p id="bpnote"></p>
  <p>The chart below is for floors $4$ squares wide and $8$, $12$ and $16$ long. With each further row there are almost three times as many patterns.</p>
  <div id="bpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0031-8914(61)90063-5">The Statistics of Dimers on a Lattice</a> - Kasteleyn (1961), the product formula.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/14786436108243366">Dimer Problem in Statistical Mechanics - an Exact Result</a> - Temperley and Fisher (1961).</li>',
]
page('broken-profile/index.html', 'Broken Profile DP and Domino Tilings', body, 'cores/broken-profile.js', demo_js, demo_html, 'bpInit(); bpGrowth();', further)
