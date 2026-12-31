import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>At a large wedding you meet a woman, and somebody says you are related. How? You both begin to count. My mother, my grandmother, her mother. At some point you both name the same person. She is your nearest common ancestor.</p>
<p>In a family that takes a minute. But a computer often has trees with a million places, and it is asked the same thing a million times. If it walks up step by step each time, it takes for ever.</p>
<p>What is the innermost folder that contains both of these files? At which version did these two branches of a program part? How far is it from here to there in a network without circles? All of these are the same question.</p>
<p>I like it because there are two completely different ways to do it quickly, and both fit on half a page.</p>

<h3 id="walking-up">Two Cousins</h3>
<p>Here are sixteen women of a family. Each line leads up to the mother. Number $0$ is at the very top. How are $14$ and $9$ related?</p>
<img src="img/lifting.svg" alt="a family tree with 0 at the top; 14 is five generations down and 9 three; a blue arrow jumps from 14 two up to 7, gray arrows go from 7 to 3 and from 9 to 4, and 1 is marked in red"/>
<p>First bring them to the same height. $14$ is five generations below the top and $9$ is three. So $14$ goes up by two, and then both go up together:</p>
<table class="steps">
<thead><tr><th></th><th>from 14</th><th>from 9</th></tr></thead>
<tbody>
<tr><td>go up two</td><td>12, 7</td><td>9</td></tr>
<tr><td>both one up</td><td>3</td><td>4</td></tr>
<tr><td>both one up</td><td class="result">1</td><td class="result">1</td></tr>
</tbody>
</table>
<p>They meet at $1$, and she is the answer. You also know how far apart they are. It is four steps from $14$ up to $1$ and two down to $9$, so six in all.</p>
<p>That is simple and right. It only takes long when the tree is very deep.</p>

<h3 id="binary-lifting">Large Jumps</h3>
<p>Suppose every woman knows not only her mother. She also knows who is two above her, who is four above her, then eight, sixteen and so on. Then you can go up $13$ generations in three jumps, since $13 = 8 + 4 + 1$.</p>
<p>It is easy to find out. <b>Who is four above me? The one who is two above the one who is two above me.</b> So each row of the list follows from the one before.</p>
<p>Now $14$ goes up by two in one jump, to $7$. After that $7$ and $9$ are at the same height. Try the large jumps first:</p>
<table class="steps">
<thead><tr><th>jump</th><th>from 7</th><th>from 9</th><th></th></tr></thead>
<tbody>
<tr><td>2 up</td><td>1</td><td>1</td><td>the same, so too far</td></tr>
<tr><td>1 up</td><td>3</td><td>4</td><td class="result">different, so jump</td></tr>
</tbody>
</table>
<p>Why is it too far if they land on the same one? She is a common ancestor, but perhaps not the nearest. There could be one below her. So you only jump as long as they stay <em>apart</em>. In the end they are just below the answer, and it is the mother of both.</p>
<p>With a million generations you need forty jumps at most, and not a million steps.</p>

<h3 id="the-euler-tour">A Walk through the Family</h3>
<p>The second way needs no jumps at all. Take a pencil and walk once round the whole tree. Write down everybody you come past, on the way down and on the way back up. Beside each number write the generation.</p>
<p>Now look at the piece of the list between $14$ and $9$:</p>
<img src="img/euler.svg" alt="a piece of the list: 12, 14, 12, 7, 3, 8, 3, 1, 4, 9, 4 with their generations below; from 14 to 9 it is shaded, and the 1 with generation 1 is marked in red"/>
<p>To get from $14$ to $9$ you had to go up to their common ancestor and down again. But never higher. <b>So she is the one with the smallest generation in this piece.</b></p>
<p>And the smallest number in a piece of a list can be found in one step. You only have to prepare it. For each place write down the smallest of the next two, of the next four, of the next eight. Any piece can then be covered with two of those. They may overlap, since the smallest stays the smallest even if you look at it twice.</p>
<p>For a million women this list takes about a second to build, the one with the jumps a quarter of that. But then a million questions take only a sixth of a second with the walk, and more than a second with the jumps.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how often you ask:</p>
<ul>
<li><b>Once, or the tree is flat.</b> Walk up step by step. It is five lines.</li>
<li><b>Often.</b> Take the jumps. They are easy to write, and they also tell you who is a hundred above somebody.</li>
<li><b>Very, very often.</b> Then the walk is worth it.</li>
<li><b>You want the sum along the way, and it changes.</b> See <a href="../heavy-light/index.html">cutting the tree into long roads</a>.</li>
<li><b>Branches are moved around.</b> Then nothing prepared stays true. See <a href="../link-cut-tree/index.html">trees that you can take apart</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>One is above the other.</b> The nearest common ancestor of a woman and her granddaughter is the woman herself. After you have brought both to the same height, look if they are the same already.</p>
<p><b>Who is above the top?</b> Say that the topmost is her own mother. Then a jump that is too large ends there and does no harm.</p>
<p><b>Very deep trees.</b> A function that calls itself for each generation breaks at some depth. Go through the tree with a list of your own.</p>
<p><b>The jumps need space.</b> For a million women it is twenty numbers each. That is a hundred megabytes in some languages.</p>
<p>In books this is the lowest common ancestor, the jumps are binary lifting, and the walk is an Euler tour. Dov Harel and Robert Tarjan showed in 1984 that one can answer in a single step. The simple way with the walk is from Michael Bender and Martín Farach-Colton, 2000.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>prepare(mother) {
  up[0][v] <- mother of v
  for k = 1, 2, ...:         # 2, 4, 8, ... above
    up[k][v] <- up[k - 1][ up[k - 1][v] ]
}

nearest(u, v) {
  let u be the one further down
  for k from the largest down to 0:
    if u is still 2^k or more below v: u <- up[k][u]
  if u = v: return u

  for k from the largest down to 0:
    if up[k][u] != up[k][v] {     # stay apart
      u <- up[k][u]; v <- up[k][v]
    }
  return the mother of u
}

by_walk(u, v) =
  the one with the smallest generation
  between u and v in the list
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click on two people in the tree. The blue arrows bring the lower one up, the grey ones are the jumps of both together, and their nearest common ancestor is red. Below is the list of the walk. Try somebody and her own grandmother.</p>
'''
demo_js = ESC + r'''

let lcaParent = [], lcaPick = [], lcaL = null, lcaE = null;
function lcaRandom(n) {
    lcaParent = [-1];
    for (let v = 1; v < n; v++) lcaParent.push(Math.max(0, v - 1 - Math.floor(Math.random() * Math.min(v, 4))));
    lcaL = new LCALifting(lcaParent); lcaE = new LCAEuler(lcaParent);
    lcaPick = [n - 1, Math.floor(n / 2)];
    lcaDraw();
}
function lcaDraw() {
    const P = lcaParent, n = P.length, kids = P.map(() => []);
    P.forEach((p, v) => { if (p >= 0) kids[p].push(v); });
    const xs = new Array(n).fill(0); let leaf = 0;
    const place = v => { if (!kids[v].length) { xs[v] = leaf++; return; } kids[v].forEach(place); xs[v] = (xs[kids[v][0]] + xs[kids[v][kids[v].length - 1]]) / 2; };
    place(0);
    const depth = lcaL.depth, DX = Math.min(48, 640 / Math.max(1, leaf)), DY = 50, R = 13, X0 = 24, Y0 = 22;
    const X = v => X0 + xs[v] * DX, Y = v => Y0 + depth[v] * DY, W = X0 * 2 + (leaf - 1) * DX, H = Y0 + Math.max(...depth) * DY + 24;
    const [u, v] = lcaPick, trace = [], w = u >= 0 && v >= 0 ? lcaL.lca(u, v, trace) : -1;
    let svg = '<svg id="lcasvg" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a family tree; click on two people">';
    for (let x = 1; x < n; x++) svg += '<line x1="' + X(x) + '" y1="' + Y(x) + '" x2="' + X(P[x]) + '" y2="' + Y(P[x]) + '" stroke="#cccccc"/>';
    const jump = (a, b, col, side) => { const bend = side * 34; svg += '<path d="M' + (X(a) + side * 12) + ',' + (Y(a) - 6) + ' C' + (X(a) + bend) + ',' + (Y(a) - 26) + ' ' + (X(b) + bend) + ',' + (Y(b) + 26) + ' ' + (X(b) + side * 12) + ',' + (Y(b) + 6) + '" fill="none" stroke="' + col + '" stroke-width="1.8"/>'; };
    for (const t of trace) { if (t[0] === 'lift') jump(t[1], t[2], 'blue', 1); else { jump(t[1], t[2], 'gray', -1); jump(t[3], t[4], 'gray', 1); } }
    for (let x = 0; x < n; x++) {
        const col = x === w ? 'red' : x === u || x === v ? 'blue' : 'black';
        svg += '<circle data-v="' + x + '" cx="' + X(x) + '" cy="' + Y(x) + '" r="' + R + '" fill="white" stroke="' + col + '" stroke-width="' + (col === 'black' ? 1 : 2.5) + '" style="cursor: pointer;"/><text x="' + X(x) + '" y="' + (Y(x) + 5) + '" text-anchor="middle" font-size="13" pointer-events="none">' + x + '</text>';
    }
    svg += '</svg>';
    const T = lcaE.tour, CW = Math.min(22, 680 / T.length);
    let a = lcaE.first[u], b = lcaE.first[v]; if (a > b) [a, b] = [b, a];
    let lo = a; for (let i = a; i <= b; i++) if (lcaE.depthAt[i] < lcaE.depthAt[lo]) lo = i;
    let tour = '<svg viewBox="0 0 ' + (T.length * CW + 4) + ' 58" width="' + (T.length * CW + 4) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the list of the walk with the generations">';
    T.forEach((x, i) => {
        const inr = i >= a && i <= b, m = i === lo;
        tour += '<rect x="' + (2 + i * CW) + '" y="2" width="' + CW + '" height="24" fill="' + (inr ? '#eef2ff' : 'white') + '" stroke="' + (m ? 'red' : 'black') + '" stroke-width="' + (m ? 2 : 0.6) + '"/><text x="' + (2 + i * CW + CW / 2) + '" y="19" text-anchor="middle" font-size="11">' + x + '</text>';
        tour += '<text x="' + (2 + i * CW + CW / 2) + '" y="44" text-anchor="middle" font-size="10" fill="' + (m ? 'red' : 'gray') + '">' + lcaE.depthAt[i] + '</text>';
    });
    tour += '</svg>';
    const lifts = trace.filter(t => t[0] === 'lift').length, both = trace.length - lifts;
    const note = 'The nearest common ancestor of ' + u + ' and ' + v + ' is <b>' + w + '</b>. It took ' + (lifts === 0 ? 'no jump' : lifts + (lifts === 1 ? ' jump' : ' jumps')) + ' to bring them to the same height and ' + (both === 0 ? 'none' : both) + ' together. In the list below, ' + lcaE.lca(u, v) + ' has the smallest generation between them. They are ' + (depth[u] + depth[v] - 2 * depth[w]) + ' steps apart.';
    document.getElementById('lcaout').innerHTML = svg + '<p>' + note + '</p>' + tour;
    document.getElementById('lcasvg').addEventListener('click', ev => {
        const c = ev.target.closest('[data-v]'); if (!c) return;
        lcaPick = [lcaPick[1], Number(c.getAttribute('data-v'))]; lcaDraw();
    });
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="lcaRandom(16)">Another family</button>
  <button onClick="lcaRandom(28)">A larger one</button>
  <div id="lcaout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0213024">Fast Algorithms for Finding Nearest Common Ancestors</a> - Harel and Tarjan (1984), the first $O(1)$ queries after linear preprocessing.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/10719839_9">The LCA Problem Revisited</a> - Bender and Farach-Colton (2000), the Euler tour, sparse tables and the $\\pm 1$ trick.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - another structure built from powers of two.</li>',
]
page('lowest-common-ancestor/index.html', 'Lowest Common Ancestor', body, 'cores/lowest-common-ancestor.js', demo_js, demo_html, 'lcaRandom(16);', further)
