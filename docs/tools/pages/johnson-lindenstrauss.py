import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You know a thousand people, and each of them is described by a million numbers. Who is like whom? To compare two of them, you have to go through a million numbers every time.</p>
<p>Is there a shorter description? You could try to find out which numbers are important. But you don't have to. Take random mixtures of all of them. With $768$ mixtures for each person, every distance between two people is right to within $30\%$.</p>
<p>That sounds too good to be true. You didn't even look at the people. And it would be the same $768$ if each had a billion numbers.</p>
<p>Search engines, photo collections and language models describe things by long lists of numbers. Many of them make the lists shorter in this way before they search. William Johnson and Joram Lindenstrauss proved it in 1984, for quite another purpose.</p>
<p>I like it because knowing nothing is no disadvantage here.</p>

<h3 id="two-people">Two People, Three Numbers</h3>
<p>Ann is $(4, 1, 3)$ and Ben is $(3, 3, 1)$. How far apart are they? The differences are $1$, $-2$ and $2$. Square them and add, and you get $1 + 4 + 4 = 9$. So the distance is $\sqrt 9 = 3$.</p>
<p>Now make a mixture. Toss a coin for each of the three places, plus or minus, and add up. Use the same signs for both. Then look at the difference:</p>
<table class="steps">
<thead><tr><th>signs</th><th>Ann</th><th>Ben</th><th>difference</th><th>squared</th></tr></thead>
<tbody>
<tr><td>+ + +</td><td>8</td><td>7</td><td>1</td><td>1</td></tr>
<tr><td>+ + &minus;</td><td>2</td><td>5</td><td>&minus;3</td><td>9</td></tr>
<tr><td>+ &minus; +</td><td>6</td><td>1</td><td>5</td><td>25</td></tr>
<tr><td>&minus; + +</td><td>0</td><td>1</td><td>&minus;1</td><td>1</td></tr>
<tr><td colspan="4">average</td><td class="result">9</td></tr>
</tbody>
</table>
<p>One mixture alone tells you very little. It may say $1$, and it may say $25$. But <b>the average is exactly $9$</b>, the right answer. (With all signs turned round you get the same squares, so these four are all there is.)</p>
<p><b>That is no accident.</b> Square $1 - 2 + 2$, and you get $1 + 4 + 4$ and some mixed products. The mixed products have a plus as often as a minus. So on average they cancel, and only the squares are left.</p>

<h3 id="one-length">How Many Mixtures?</h3>
<p>For three numbers this saves nothing. But the trick doesn't care how many numbers there were. For a million it is the same. Take some random mixtures, square, and average.</p>
<p>The more you take, the better it gets. Here are the distances between $60$ points with $500$ numbers each. $1$ would be exactly right:</p>
<img src="img/ratios.svg" alt="three curves of the distance after mixing divided by the true one, for 1770 pairs; with 20 mixtures it is wide, from 0.5 to 1.7; with 80 it goes from 0.74 to 1.19; with 320 it is a narrow peak from 0.86 to 1.14"/>
<p>With $320$ mixtures all distances are right to within $14\%$. If you want half the error, take four times as many.</p>

<h3 id="all-pairs">All Pairs at the Same Time</h3>
<p>A thousand people make half a million pairs. Every one of them should come out right. With so many, isn't there always one that goes wrong?</p>
<p>No, and this is the best part. The chance of a large error falls extremely fast. With every few mixtures more, it is halved. So for twice as many people you need only a handful more:</p>
<table class="steps">
<thead><tr><th>people</th><th>mixtures, 30% off at most</th></tr></thead>
<tbody>
<tr><td>100</td><td>512</td></tr>
<tr><td>1,000</td><td>768</td></tr>
<tr><td>a million</td><td>1,536</td></tr>
<tr><td>a billion</td><td>2,303</td></tr>
</tbody>
</table>
<p><b>How many numbers each person had doesn't appear in this table at all.</b></p>
<p>These are the numbers from the proof, and it is careful. In our test $120$ mixtures were enough for $100$ points, and not $512$. Try half of it and measure.</p>

<h3 id="cheaper-matrices">Making It Cheap</h3>
<p>For each mixture you go through all the numbers once. There are ways to do less:</p>
<ul>
<li><b>Leave most of them out.</b> Dimitris Achlioptas showed in 2003 that you may skip two thirds. For each number, roll a die. For a $1$ add it, for a $6$ subtract it, and otherwise leave it out. Then multiply the result by $\sqrt 3$.</li>
<li><b>Stir first, then pick.</b> Mix all numbers in one go with a fast method that is related to the <a href="../fft/index.html">Fourier transform</a>. After that every number holds a bit of everything, and you simply take a few hundred of them.</li>
<li><b>Mix while the data come in.</b> You can keep the mixtures of a long stream up to date without storing it. That is <a href="../count-sketch/index.html">Count Sketch</a>.</li>
</ul>

<h3 id="what-it-keeps">What Stays and What Doesn't</h3>
<p><b>Groups stay.</b> In our test there were ten groups of points with $1{,}000$ numbers each. With $20$ mixtures, the nearest neighbour was still from the same group in $99\%$ of the cases.</p>
<p><b>Angles stay too</b>, and so does everything else that can be worked out from distances.</p>
<p><b>The exact order doesn't.</b> If one neighbour is only $1\%$ nearer than another, they may change places. So use the short lists to find the best hundred, and then compare those with the full numbers.</p>
<p><b>The meaning is gone.</b> A mixture has no name. You can't ask any more how old somebody is.</p>
<p><b>If you want as few numbers as possible</b> and may look at the data first, there are better methods, such as principal component analysis. They find the directions that matter. But they take longer, and new kinds of people may not fit.</p>
<p>In books the mixtures are a random matrix $A$, and you compute $Ax$ for each point $x$. For $n$ points and an error of at most $\varepsilon$, about $\ln n / \varepsilon^2$ mixtures are needed, times a small number.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shorten(points, off) {       # off: the error, as 0.3
  n <- how many points there are
  k <- 4 * ln(n) / (off^2 / 2 - off^3 / 3)
  for each of the k mixtures:
    toss a coin for every place, +1 or -1
  for each point x {
    for each mixture m:
      y[m] <- sum of sign * number, over all places
    divide y by sqrt(k)
    output y
  }
}
# the signs are the same for all points
</code></pre>

<h3 id="demo">Demo</h3>
<p>The page makes random points and mixes them down. The picture shows how right the distances are over all pairs, where $1$ is exact. Take fewer mixtures, and the picture gets wider. Then change how many numbers each point has, and almost nothing happens.</p>
'''
demo_js = ESC + r'''

let jlX = null, jlKey = '';
function jlRun() {
    const n = Math.floor(Number(document.getElementById('jln').value)), d = Math.floor(Number(document.getElementById('jld').value)), k = Math.floor(Number(document.getElementById('jlk').value)), kind = document.getElementById('jlm').value, out = document.getElementById('jlout');
    if (!(n >= 2 && n <= 300 && d >= 1 && d <= 20000 && k >= 1 && k <= 4000 && n * d <= 2e6 && n * d * k <= 3e8)) { out.textContent = 'Take 2 to 300 points, up to 20,000 numbers and up to 4,000 mixtures. All three multiplied may be at most 300 million.'; return; }
    if (jlKey !== n + ',' + d) { const rnd = seeded(n * 7919 + d); jlX = Array.from({ length: n }, () => Float64Array.from({ length: d }, () => gaussian(rnd))); jlKey = n + ',' + d; }
    const t0 = performance.now(), A = kind === 'sparse' ? sparseMatrix(k, d, k) : gaussianMatrix(k, d, k), Y = jlX.map(x => project(A, x)), ms = performance.now() - t0;
    const r = distortion(jlX, Y), lo = Math.min(0.4, r.lo), hi = Math.max(1.6, r.hi), B = 60, h = new Array(B).fill(0);
    r.ratios.forEach(v => { const b = Math.min(B - 1, Math.floor((v - lo) / (hi - lo) * B)); h[b]++; });
    const W = 440, H = 180, top = Math.max(...h), X = v => 10 + (v - lo) / (hi - lo) * (W - 20);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 30) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    h.forEach((v, b) => { const x = 10 + b * (W - 20) / B, y = H - v / top * (H - 10); svg += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + ((W - 20) / B - 0.5).toFixed(1) + '" height="' + (H - y).toFixed(1) + '" fill="#2962ff" fill-opacity="0.6"/>'; });
    [1 - 0.3, 1, 1 + 0.3].forEach(v => svg += '<line x1="' + X(v) + '" y1="0" x2="' + X(v) + '" y2="' + H + '" stroke="gray" stroke-dasharray="4 3"/><text x="' + X(v) + '" y="' + (H + 16) + '" text-anchor="middle" font-size="11" fill="gray">' + v + '</text>');
    svg += '</svg>';
    const need = [0.5, 0.3, 0.1].map(e => 'ε = ' + e + ': k = ' + jlDimension(n, e).toLocaleString('en-US')).join(', ');
    out.innerHTML = svg + '<p>' + r.ratios.length.toLocaleString('en-US') + (r.ratios.length === 1 ? ' pair' : ' pairs') + ', from ' + d.toLocaleString('en-US') + ' numbers to ' + k.toLocaleString('en-US') + ' (' + ms.toFixed(0) + ' ms). The distances came out between ' + r.lo.toFixed(3) + ' and ' + r.hi.toFixed(3) + ' times the true ones, so the worst is ' + (100 * r.eps).toFixed(1) + '% off. To promise that, the proof would ask for ' + need + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  points <input id="jln" value="100" size="4"/> numbers each <input id="jld" value="2000" size="6"/> mixtures <input id="jlk" value="100" size="5"/>
  <select id="jlm" onchange="jlRun()"><option value="gauss">use every number</option><option value="sparse">leave out two thirds</option></select>
  <button onClick="jlRun()">Mix</button>
  <div id="jlout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/conm/026/737400">Extensions of Lipschitz Mappings into a Hilbert Space</a> - Johnson and Lindenstrauss (1984), Contemporary Mathematics 26.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/rsa.10073">An Elementary Proof of a Theorem of Johnson and Lindenstrauss</a> - Dasgupta and Gupta (2003), Random Structures and Algorithms.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(03)00025-4">Database-Friendly Random Projections: Johnson-Lindenstrauss with Binary Coins</a> - Achlioptas (2003).</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/060673096">The Fast Johnson-Lindenstrauss Transform and Approximate Nearest Neighbors</a> - Ailon and Chazelle (2009).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/FOCS.2017.64">Optimality of the Johnson-Lindenstrauss Lemma</a> - Larsen and Nelson (2017).</li>',
]
page('johnson-lindenstrauss/index.html', 'Johnson-Lindenstrauss Random Projections', body, 'cores/johnson-lindenstrauss.js', demo_js, demo_html, 'jlRun();', further)
