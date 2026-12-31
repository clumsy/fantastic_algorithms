import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Six towns are joined by five roads, just so many that you can get from each to every other. You want to tell a friend on the phone which roads there are. How many numbers do you have to say?</p>
<p>For each road you could say both ends, so ten numbers. But <b>four are enough</b>. From them your friend can draw the whole map, without a mistake.</p>
<p>In how many ways can you build five roads between six towns? With this trick you know that at once. It is $6 \cdot 6 \cdot 6 \cdot 6 = 1296$. It is also the quickest way to draw a network of roads at random, so that each has the same chance.</p>
<p>I like it because you take the map apart bit by bit, write down hardly anything, and still nothing gets lost.</p>

<h3 id="encoding">Six Towns</h3>
<p>The roads go from 1 to 4, from 2 to 4, from 3 to 5, from 4 to 5 and from 5 to 6. Now always look for the <b>smallest town at the end of a road</b>, that is, one with only a single road left. Write down where this road leads, and strike the town out:</p>
<table class="steps">
<thead><tr><th>at the end of a road</th><th>smallest</th><th>its road leads to</th></tr></thead>
<tbody>
<tr><td>1, 2, 3, 6</td><td>1</td><td class="result">4</td></tr>
<tr><td>2, 3, 6</td><td>2</td><td class="result">4</td></tr>
<tr><td>3, 4, 6</td><td>3</td><td class="result">5</td></tr>
<tr><td>4, 6</td><td>4</td><td class="result">5</td></tr>
</tbody>
</table>
<p>Now only two towns are left, 5 and 6, and there you stop. The last road is clear without saying. So you tell your friend 4, 4, 5, 5.</p>
<img src="img/steps.svg" alt="the map with six towns, and beside it what is left after each step; the town that is struck out is orange; below it the numbers 4, 4, 5, 5"/>

<h3 id="decoding">Your Friend Draws the Map</h3>
<p>He has 4, 4, 5, 5. As there are four numbers, there must be six towns. Which ones don't occur? 1, 2, 3 and 6. <b>A town that doesn't occur is at the end of a road.</b> For if a town has more than one road, at some time a neighbour of it is struck out, and then it is written down.</p>
<p>The smallest of them is 1, so you have struck that one out first, and its road leads to the first number, 4:</p>
<table class="steps words">
<thead><tr><th>numbers left</th><th>smallest that is missing</th><th>so a road</th></tr></thead>
<tbody>
<tr><td>4, 4, 5, 5</td><td>1</td><td>1 to 4</td></tr>
<tr><td>4, 5, 5</td><td>2</td><td>2 to 4</td></tr>
<tr><td>5, 5</td><td>3</td><td>3 to 5</td></tr>
<tr><td>5</td><td>4, it doesn't occur any more</td><td>4 to 5</td></tr>
<tr><td></td><td>5 and 6 are left</td><td class="result">5 to 6</td></tr>
</tbody>
</table>
<p>These are exactly the five roads. Each of his steps is the same as yours. That is why nothing can go wrong.</p>

<h3 id="how-many-maps">How Many Maps Are There?</h3>
<p>From every map come four numbers. And whatever four numbers from 1 to 6 you say, your friend can draw a map from them. Even from 3, 3, 3, 3. Then all the roads lead to town 3. So there are just as many maps as ways to say four numbers from 1 to 6.</p>
<table class="steps">
<thead><tr><th>towns</th><th>numbers</th><th>maps</th></tr></thead>
<tbody>
<tr><td>3</td><td>1</td><td>3</td></tr>
<tr><td>4</td><td>2</td><td>4 · 4 = 16</td></tr>
<tr><td>5</td><td>3</td><td>5 · 5 · 5 = 125</td></tr>
<tr><td>6</td><td>4</td><td class="result">1,296</td></tr>
<tr><td>10</td><td>8</td><td>100,000,000</td></tr>
</tbody>
</table>
<p>So for $n$ towns there are $n^{n-2}$. And if you want to draw one at random, simply throw a die four times.</p>
<p>You also see at once how many roads a town has. It is one more than it occurs in the numbers. The 4 occurs twice, so three roads lead there.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to do:</p>
<ul>
<li><b>Draw a network of roads at random between towns that may all be joined.</b> Take this.</li>
<li><b>Only certain roads are possible.</b> Then take a <a href="../wilson/index.html">walk without a goal</a>.</li>
<li><b>Count the networks when only certain roads are possible.</b> For that there is a <a href="../matrix-tree/index.html">small table</a>.</li>
<li><b>Store a network of roads.</b> Usually it is more practical to write down for each town where the road to the capital leads. That is hardly longer, and you can work with it at once.</li>
<li><b>The cheapest network.</b> See <a href="../minimum-spanning-tree/index.html">seven villages</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Always the smallest one.</b> If you take any town at the end of a road, your friend can't know which one it was.</p>
<p><b>A town can become the end of a road later.</b> When 1 and 2 are gone, only one road is left at 4. From then on it counts too.</p>
<p><b>Stop at two towns.</b> If you go on, you say one number too many.</p>
<p><b>With many towns don't search anew each time.</b> Put all ends into a <a href="../binary-heap/index.html">heap</a>. Then you find the smallest quickly.</p>
<p>Heinz Prüfer published it in 1918. The number of maps was already known before that. It is named after Arthur Cayley.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>say(map with n towns) {
  repeat n - 2 times {
    t <- the smallest town with a single road
    say where its road leads
    strike out t and its road
  }
}

draw(numbers) {
  n <- how many numbers there are + 2
  for each number c, from the first {
    t <- the smallest town that isn't used up
         and doesn't occur in c and what follows
    draw a road from t to c
    t is used up
  }
  draw a road between the two that are left
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Say some numbers and see which map comes out. For four numbers there are the towns 1 to 6. The blue ones are at the end of a road, and they don't occur in the numbers. Try 3, 3, 3, 3 and then 1, 2, 3, 4. Then have one drawn at random with thirty towns.</p>
'''
demo_js = ESC + r'''

function pfDraw(n, E, seq) {
    // a simple layered drawing: breadth-first from the vertex with the largest degree
    const adj = Array.from({ length: n }, () => []); E.forEach(([a, b]) => { adj[a].push(b); adj[b].push(a); });
    let root = 0; for (let v = 1; v < n; v++) if (adj[v].length > adj[root].length) root = v;
    const depth = new Array(n).fill(-1), order = [root], par = new Array(n).fill(-1); depth[root] = 0;
    for (let i = 0; i < order.length; i++) for (const w of adj[order[i]]) if (depth[w] < 0) { depth[w] = depth[order[i]] + 1; par[w] = order[i]; order.push(w); }
    const kids = Array.from({ length: n }, () => []); for (const v of order) if (par[v] >= 0) kids[par[v]].push(v);
    const X = new Array(n); let c = 0;
    const place = v => { if (!kids[v].length) { X[v] = c++; return; } kids[v].forEach(place); X[v] = (X[kids[v][0]] + X[kids[v][kids[v].length - 1]]) / 2; };
    place(root);
    const maxD = Math.max(...depth), px = v => 20 + X[v] / Math.max(1, c - 1) * 440, py = v => 20 + depth[v] * (220 / Math.max(1, maxD));
    let svg = '<svg viewBox="0 0 480 260" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the map">';
    E.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    const r = n > 30 ? 6 : 12;
    for (let v = 0; v < n; v++) svg += '<circle cx="' + px(v) + '" cy="' + py(v) + '" r="' + r + '" fill="' + (adj[v].length === 1 ? '#dde6ff' : 'white') + '" stroke="black"/>' + (n <= 30 ? '<text x="' + px(v) + '" y="' + (py(v) + 4) + '" text-anchor="middle" font-size="13">' + (v + 1) + '</text>' : '');
    document.getElementById('pffig').innerHTML = svg + '</svg>';
}
function pfFromCode() {
    const out = document.getElementById('pfnote');
    try {
        const seq = document.getElementById('pfc').value.split(/[\s,]+/).filter(Boolean).map(v => Number(v) - 1), n = seq.length + 2;
        if (seq.some(v => !Number.isInteger(v) || v < 0 || v >= n)) throw new Error('With ' + (n - 2) + ' numbers there are ' + n + ' towns, so only 1 to ' + n + ' are possible.');
        const E = decode(seq, n), back = encode(n, E);
        pfDraw(n, E, seq);
        const leaves = Array.from({ length: n }, (_, v) => v).filter(v => !seq.includes(v));
        out.innerHTML = 'There are ' + n + ' towns. The blue ones don’t occur in the numbers, ' + leaves.map(v => v + 1).join(', ') + '. If you take the map apart again, ' + (JSON.stringify(back) === JSON.stringify(seq) ? 'the same numbers come out' : 'OTHER NUMBERS COME OUT, ' + back.map(v => v + 1).join(', ')) + '. Between ' + n + ' towns there are ' + n + '<sup>' + (n - 2) + '</sup> = ' + (BigInt(n) ** BigInt(n - 2)).toLocaleString('en') + ' maps.';
    } catch (e) { out.textContent = String(e.message || e); }
}
function pfRandom() { const n = +document.getElementById('pfn').value; document.getElementById('pfc').value = Array.from({ length: n - 2 }, () => 1 + Math.floor(Math.random() * n)).join(', '); pfFromCode(); }
'''
demo_html = r'''
<div id="demo">
  <p><label>numbers <input id="pfc" value="4, 4, 5, 5" size="30" onchange="pfFromCode()" /></label> <button onClick="pfFromCode()">Draw the map</button></p>
  <p><label>at random with <select id="pfn"><option>8</option><option selected>14</option><option>30</option><option>80</option></select> towns</label> <button onClick="pfRandom()">Draw one</button></p>
  <div id="pffig"></div>
  <p id="pfnote"></p>
</div>'''
further = [
 '<li>Neuer Beweis eines Satzes über Permutationen - Heinz Prüfer, Archiv der Mathematik und Physik 27 (1918), the code and Cayley\'s formula.</li>',
 '<li><a href="../wilson/index.html">Wilson\'s Algorithm</a> - uniform spanning trees of any graph, not just of the complete one.</li>',
]
page('prufer-code/index.html', 'Prüfer Codes', body, 'cores/prufer-code.js', demo_js, demo_html, 'pfFromCode();', further)
