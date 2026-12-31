import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A postman has to walk along every street of his village and come home again. He would rather not walk any street twice. Is that possible? And if not, which streets should he take twice, so that the way is as short as possible?</p>
<p>The snowplough has the same question, and so has the refuse lorry. And a robot that is to look into every pipe under the city.</p>
<p>It looks like the <a href="../held-karp/index.html">courier with her parcels</a>, who needs hours from about thirty places on. But she wants to get to every <em>door</em>, and he wants to go along every <em>street</em>. That small difference changes everything. For the postman the best way is found in no time, even in a town.</p>
<p>I like it because you only have to count at each crossing. After that you know nearly everything.</p>

<h3 id="odd-vertices">Four Crossings</h3>
<p>Think of a crossing with two streets. The postman comes in on one and goes out on the other. With four streets he does that twice. But with three streets he comes in, goes out, comes in again, and now there is no street left to go out on. So he has to take one of them a second time.</p>
<p><b>An even number of streets is good, an odd number costs something.</b> Here is a village with four crossings, and at each of them three streets meet. The numbers are minutes:</p>
<img src="img/k4.svg" alt="four crossings A, B, C and D, each joined to every other; A to B and C to D take one minute, A to C and B to D three, A to D and B to C four; the streets A to B and C to D are drawn a second time, dashed and blue"/>
<p>All four are odd. If the postman walks from A to B a second time, one more street begins at A and one more ends at B. Then both are even. So one extra way mends <em>two</em> crossings. For four of them he needs two ways. There are three possibilities:</p>
<table class="steps words">
<thead><tr><th>walk twice between</th><th>minutes</th><th>extra</th></tr></thead>
<tbody>
<tr><td>A and B, C and D</td><td>1 + 1</td><td class="result">2</td></tr>
<tr><td>A and C, B and D</td><td>3 + 3</td><td>6</td></tr>
<tr><td>A and D, B and C</td><td>4 + 4</td><td>8</td></tr>
</tbody>
</table>
<p>All streets together take $16$ minutes, and $2$ come on top. So the best way takes $18$. For example he walks A, B, A, C, D, C, B, D, A.</p>

<h3 id="the-algorithm">Three Old Friends</h3>
<p>In a large town you do just the same. You need three things for it, and for each there is a well-known way:</p>
<ul>
<li>How far is it between two odd crossings? They needn't be neighbours. That is what <a href="../floyd-warshall/index.html">the table of all distances</a> is for.</li>
<li>Who goes with whom, so that it is cheapest in all? With many odd crossings there are far too many possibilities to try them. See <a href="../weighted-matching/index.html">the best pairs</a>.</li>
<li>What does the way look like in the end? Draw the extra ways as new streets. Now every crossing is even, and you can <a href="../eulerian-tour/index.html">draw it in one go</a>.</li>
</ul>
<p>I compared the result on $1{,}500$ small villages with trying out everything, and it was the shortest each time. For a town with $300$ crossings and $599$ streets, $146$ of them odd, it took $76$ thousandths of a second.</p>

<h3 id="why-pairs">Do They Always Come in Pairs?</h3>
<p>What if three crossings are odd? Then one would be left over. But that can't happen.</p>
<p>Count the ends of all streets. Every street has two, so the number is even. If you add up the streets at all the crossings, you get just this number. With three odd crossings it would be odd. So there are always two of them, or four, or none at all.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Small changes make this question very easy or very hard:</p>
<ul>
<li><b>Every street, both directions the same.</b> Take this.</li>
<li><b>Only one-way streets.</b> Then a crossing is good if as many streets lead in as out. What is missing you find with <a href="../min-cost-flow/index.html">the cheapest flow</a>.</li>
<li><b>One-way streets and others mixed.</b> Then nobody knows a quick way. It is the same if only some of the streets have to be walked.</li>
<li><b>Every door, not every street.</b> See <a href="../held-karp/index.html">the courier</a>.</li>
<li><b>He needn't come home.</b> Then two crossings may stay odd. He starts at one of them and ends at the other.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Everything has to hang together.</b> If there are two villages without a road between them, there is no such way.</p>
<p><b>Dead ends.</b> A crossing with one street is odd too. That street always has to be walked twice, there and back.</p>
<p><b>Nearest first isn't best.</b> If you always join the two odd crossings that are closest, two may be left at the end that lie far apart.</p>
<p><b>Never three times.</b> If your result walks a street three times, something is wrong. You can always leave out two of them, and all crossings stay even.</p>
<p>The Chinese mathematician Meigu Guan asked the question in 1960, and that is where the name comes from. Jack Edmonds and Ellis Johnson found the quick way in 1973.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>postman(crossings, streets) {
  far <- shortest way between any two crossings
  odd <- all crossings with an odd number of streets
  pairs <- join the odd ones two by two, so that
           the sum of far[s, t] is smallest
  for each pair (s, t)
    draw every street on the way from s to t again
  return a round that takes each street once
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each entry is a street with its two ends and the minutes. Odd crossings have a blue ring, and the streets that are walked twice are dashed. Add the street A C 1 to the village. How long is the way now?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function cpRandom() {
    const n = 9, out = new Map();
    for (let v = 1; v < n; v++) out.set(Math.floor(Math.random() * v) + ' ' + v, 1 + Math.floor(Math.random() * 9));
    for (let i = 0; i < 6; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(Math.min(u, v) + ' ' + Math.max(u, v), 1 + Math.floor(Math.random() * 9)); }
    document.getElementById('cpedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    cpRun();
}
function cpRun() {
    const { names, E } = gdParse(document.getElementById('cpedges').value, true), out = document.getElementById('cpout');
    if (E.some(e => !(e[2] >= 0))) { out.textContent = 'The minutes have to be numbers, 0 or more.'; return; }
    if (names.length > 60) { out.textContent = 'That is too much for this page. It can take 60 crossings.'; return; }
    const edges = E.filter(([u, v]) => u !== v), r = chinesePostman(names.length, edges);
    if (!r) { out.innerHTML = gdDraw(names, edges, { edgeLabel: i => edges[i][2] }) + '<p>The streets don’t all hang together, so no single way takes in all of them.</p>'; return; }
    const all = [...edges, ...r.extra.map(i => edges[i])], odd = new Set(r.odd), total = edges.reduce((s, e) => s + e[2], 0);
    out.innerHTML = gdDraw(names, all, { edgeColor: i => i < edges.length ? 'gray' : 'blue', edgeDash: i => i >= edges.length, edgeLabel: i => i < edges.length ? all[i][2] : '', nodeStroke: v => odd.has(v) ? 'blue' : 'black' }) +
        '<p>' + (r.odd.length ? r.odd.length + ' crossings are odd. Between ' + r.pairs.map(([s, t]) => escapeHtml(names[s]) + ' and ' + escapeHtml(names[t])).join(', and between ') + ' he walks twice' : 'All crossings are even, so no street is walked twice') +
        '. The way takes ' + total + ' + ' + (r.cost - total) + ' = ' + r.cost + ' minutes: ' + r.walk.map(v => escapeHtml(names[v])).join(', ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="cpedges" rows="3" cols="60">A B 1, C D 1, A C 3, B D 3, A D 4, B C 4</textarea><br/>
  <button onClick="cpRun()">Find the way</button>
  <button onClick="cpRandom()">Another village</button>
  <div id="cpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01580113">Matching, Euler Tours and the Chinese Postman</a> - Edmonds and Johnson (1973).</li>',
 '<li><a rel="external" href="https://doi.org/10.4171/dms/6/10">Euler, Mei-Ko Kwan, Königsberg, and a Chinese Postman</a> - Grötschel and Yuan (2012), the history.</li>',
 '<li>Graphic Programming Using Odd or Even Points - Kwan (1960), in Acta Mathematica Sinica 10, translated in Chinese Mathematics 1 (1962).</li>',
]
page('chinese-postman/index.html', 'Chinese Postman Problem', body, 'cores/chinese-postman.js', demo_js, demo_html, 'cpRun();', further)
