import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You thread four beads on a string and close it to a ring. Each bead is black or white. How many different necklaces can you make?</p>
<p>For the first bead you have two choices, for the second again two, and so on. That makes $16$. But if you turn a necklace a little, it looks different and is still the same one. So there are fewer. How many?</p>
<p>With four beads you can lay all $16$ on the table and sort them. With twenty beads in ten colours there would be a hundred million million million. Then you need another way.</p>
<p>There is one, and it is strange. You never look for doubles. You only ask, for each turn, how many necklaces look the same afterwards as before. Then you take the average, and that is the answer.</p>
<p>I like it because you count things without ever finding a single one.</p>

<h3 id="averaging-fixed-points">Sixteen Necklaces</h3>
<p>Here are all $16$. Those that are the same after turning are in one box. There are six boxes, so there are six different necklaces:</p>
<img src="img/necklaces.svg" alt="the sixteen necklaces with four black or white beads, sorted into six boxes with 1, 4, 4, 2, 4 and 1 necklaces"/>
<p>Now the strange way. You can turn a necklace by no bead, by one, by two or by three. For each turn count the necklaces that look exactly the same afterwards:</p>
<table class="steps words">
<thead><tr><th>turn by</th><th>looks the same if</th><th>how many</th></tr></thead>
<tbody>
<tr><td>0</td><td>always</td><td>16</td></tr>
<tr><td>1</td><td>all beads are alike</td><td>2</td></tr>
<tr><td>2</td><td>opposite beads are alike</td><td>4</td></tr>
<tr><td>3</td><td>all beads are alike</td><td>2</td></tr>
<tr><td><b>average</b></td><td>24 divided by 4</td><td class="result">6</td></tr>
</tbody>
</table>
<p>Six again, and this time nobody has sorted anything.</p>

<h3 id="why-the-average">Why the Average?</h3>
<p>Look at it from the other side. Take one box and ask, how much do its necklaces add to the $24$?</p>
<table class="steps words">
<thead><tr><th>box</th><th>necklaces in it</th><th>each looks the same after</th><th>together</th></tr></thead>
<tbody>
<tr><td>all white</td><td>1</td><td>4 turns</td><td class="result">4</td></tr>
<tr><td>one black</td><td>4</td><td>1 turn</td><td class="result">4</td></tr>
<tr><td>black and white in turn</td><td>2</td><td>2 turns</td><td class="result">4</td></tr>
</tbody>
</table>
<p>It is always four. If a necklace looks alike from many sides, there are few of its kind, but each counts often. <b>So every box adds exactly as much as there are turns.</b> Divide by the number of turns, and you have the number of boxes.</p>

<h3 id="loops">How Do You Count Those That Look the Same?</h3>
<p>Turn by two beads. Then the first bead moves to the place of the third, and the third to that of the first. So they have to be alike. The second and the fourth too. That makes two groups, and for each group you may choose a colour. With two colours that is $2 \cdot 2 = 4$, with ten colours $100$.</p>
<p>It always goes like that. See which places swap round among each other. Each such group gets one colour. With $c$ groups and $k$ colours there are $k^c$ of them.</p>
<p>So for twenty beads in ten colours you only look at twenty turns, not at a hundred million million million necklaces.</p>

<h3 id="necklaces-and-cubes">Bracelets and Cubes</h3>
<p>A bracelet can be turned over as well. Then there are not four turns but eight. You just count the four new ones too and divide by eight.</p>
<p>A cube can be placed on the table in $24$ ways. In how many ways can you paint its six sides with three colours? Without turning it would be $729$. The average over all $24$ turns says $57$.</p>
<p>If the number of beads is a prime such as $5$ or $7$, something nice comes out along the way. All turns except the first leave only the necklaces of one colour as they are. So $k^7 - k$ must be divisible by $7$. That is <a href="../fermat-euler/index.html#alternative-intuition">a famous theorem</a> about primes, and you have proved it with beads.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know:</p>
<ul>
<li><b>How many are different, if turned ones are the same?</b> Take this.</li>
<li><b>How many of them have exactly three black beads?</b> The same idea. Only you count with powers of $x$ and not with numbers. The demo shows it for two colours.</li>
<li><b>Are these two the same?</b> See <a href="../booth-rotation/index.html">where a bracelet begins</a>.</li>
<li><b>You want to see them all.</b> Then you have to make them. If there are few, sort them. Otherwise make only those that begin with the smallest word.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't forget the turn by nothing.</b> It counts too, and it is the largest number of all.</p>
<p><b>You need all the turns.</b> If you do two of them one after the other, that has to be in your list as well. Otherwise the average isn't a whole number, or it is wrong.</p>
<p><b>May it be turned over?</b> A necklace with a front and a back may not, a bracelet may. Decide that first. The answers are different.</p>
<p><b>Dividing by four at once is wrong.</b> $16$ divided by $4$ is $4$, not $6$. Not every necklace occurs four times.</p>
<p>Augustin Cauchy and Georg Frobenius knew the rule before William Burnside wrote it into his book in 1897. George Pólya used it in 1937 to count molecules. In books it is called Burnside's lemma.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>different_ones(turns, k) {
  total <- 0
  for each turn, the one by nothing too {
    c <- into how many groups the places fall
         that move round among each other
    total <- total + k ^ c
  }
  return total / number of turns
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose what is being coloured and with how many colours. The table shows which turns there are, and how many look the same after each. For small examples you also see one of every kind. Choose the bracelet with $6$ beads and $2$ colours. How many fewer are there than with the necklace?</p>
'''
demo_js = ESC + r'''

function buGroup() {
    const kind = document.getElementById('buk').value, n = +document.getElementById('bun').value;
    if (kind === 'cube') return { G: cubeFaces(), name: 'The sides of a cube', n: 6 };
    return kind === 'necklace' ? { G: rotations(n), name: 'A necklace with ' + n + ' beads', n } : { G: dihedral(n), name: 'A bracelet with ' + n + ' beads that may be turned over', n };
}
function buRun() {
    const { G, name, n } = buGroup(), k = +document.getElementById('buc').value, K = BigInt(k);
    document.getElementById('bun').disabled = document.getElementById('buk').value === 'cube';
    const types = new Map();
    G.forEach(g => { const c = cycles(g).sort((a, b) => b - a).join(' + '); types.set(c, (types.get(c) || 0) + 1); });
    let rows = '<table class="butab"><tr><th>turns</th><th>groups of places</th><th>look the same after each</th></tr>';
    [...types].sort((a, b) => a[0].split('+').length - b[0].split('+').length).forEach(([c, m]) => rows += '<tr><td>' + m + '</td><td>' + c + '</td><td>' + k + '<sup>' + c.split('+').length + '</sup> = ' + K ** BigInt(c.split('+').length) + '</td></tr>');
    let html = rows + '</table><p>' + name + ' in ' + k + ' colours. There are ' + (K ** BigInt(n)).toLocaleString('en-US') + ' ways to colour it, ' + G.length + ' turns, and <b>' + burnside(G, k).toLocaleString('en-US') + '</b> that are really different.</p>';
    if (k === 2) html += '<p>By how many are black: ' + polyaTwoColours(G).map((c, m) => c + ' with ' + m).join(', ') + '.</p>';
    if (k ** n <= 4096) {                         // one colouring of every class, for small cases
        const seen = new Set(), reps = [];
        for (let x = 0; x < k ** n; x++) {
            const col = []; for (let i = 0, y = x; i < n; i++, y = Math.floor(y / k)) col.push(y % k);
            if (seen.has(col.join())) continue;
            reps.push(col);
            for (const g of G) { const img = new Array(n); col.forEach((c, i) => img[g[i]] = c); seen.add(img.join()); }
        }
        const COLS = ['white', 'black', '#d33', '#36c', '#2a9d3a', '#d07a00'];
        let svg = '<svg viewBox="0 0 480 ' + (Math.ceil(reps.length / 12) * 40 + 4) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="one of every kind">';
        reps.forEach((col, j) => {
            const cx = 20 + (j % 12) * 40, cy = 20 + Math.floor(j / 12) * 40, r = 12;
            if (document.getElementById('buk').value === 'cube') { const net = [[1, 0], [1, 2], [1, 1], [3, 1], [0, 1], [2, 1]]; col.forEach((c, i) => svg += '<rect x="' + (cx - 16 + net[i][0] * 8) + '" y="' + (cy - 12 + net[i][1] * 8) + '" width="8" height="8" fill="' + COLS[c] + '" stroke="black" stroke-width="0.6"/>'); }
            else { svg += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" stroke="#999999"/>'; col.forEach((c, i) => { const a = Math.PI / 2 - 2 * Math.PI * i / n; svg += '<circle cx="' + (cx + r * Math.cos(a)).toFixed(1) + '" cy="' + (cy - r * Math.sin(a)).toFixed(1) + '" r="3.5" fill="' + COLS[c] + '" stroke="black" stroke-width="0.6"/>'; }); }
        });
        html += svg + '</svg>' + (document.getElementById('buk').value === 'cube' ? '<p class="bunote">Each cube is unfolded. The top is above, the bottom below, and the four sides stand side by side.</p>' : '');
    }
    document.getElementById('buout').innerHTML = html;
}
'''
demo_html = r'''
<style>.butab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .butab td, .butab th { padding: 0.1em 0.7em; text-align: right; } .bunote { font-size: 0.8em; }</style>
<div id="demo">
  <label>what <select id="buk" onchange="buRun()"><option value="necklace" selected>necklace</option><option value="bracelet">bracelet</option><option value="cube">cube</option></select></label>
  <label>beads <select id="bun" onchange="buRun()"><option selected>4</option><option>6</option><option>8</option><option>12</option><option>30</option></select></label>
  <label>colours <select id="buc" onchange="buRun()"><option selected>2</option><option>3</option><option>4</option><option>10</option></select></label>
  <div id="buout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02546665">Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen</a> - Pólya (1937).</li>',
 '<li>Theory of Groups of Finite Order - Burnside (1897), where the lemma became known.</li>',
]
page('burnside/index.html', 'Burnside\u2019s Lemma and Pólya Counting', body, 'cores/burnside.js', demo_js, demo_html, 'buRun();', further)
