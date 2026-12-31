import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five boats lie in a harbour and are tied to each other with ropes, some with many and some with few. A storm is coming. Where do they come apart most easily? You are looking for the place at which <b>the fewest ropes have to break</b> until there are two groups.</p>
<p>First you look at each boat by itself. Which one hangs on the fewest ropes? But the weakest place may also lie between two groups in which all are tied together tightly. And there are a great many ways to make two groups.</p>
<p>The same question comes up with cables between computers, with roads between towns, and with friends who fall out. A picture can be cut in two in this way too, so that a person comes away from the background.</p>
<p>The method for it is surprisingly short. Fetch the boats one after the other, always the one that is tied on most tightly. Then look at the last one.</p>
<p>I like it because in each round you find the weakest place between two boats, only you can't choose which two.</p>

<h3 id="maximum-adjacency-order">Five Boats</h3>
<p>The numbers say how many ropes there are between two boats:</p>
<img src="img/boats.svg" alt="five boats A to E; between A and B are 4 ropes, between B and C 3, A and C 2, C and D 2, D and E 5, A and E 1"/>
<p>Begin with A. Now always fetch the boat that has <b>the most ropes to those already fetched</b>:</p>
<table class="steps">
<thead><tr><th>fetched</th><th>B</th><th>C</th><th>D</th><th>E</th></tr></thead>
<tbody>
<tr><td>A</td><td class="result">4</td><td>2</td><td>0</td><td>1</td></tr>
<tr><td>A B</td><td></td><td class="result">5</td><td>0</td><td>1</td></tr>
<tr><td>A B C</td><td></td><td></td><td class="result">2</td><td>1</td></tr>
<tr><td>A B C D</td><td></td><td></td><td></td><td class="result">6</td></tr>
</tbody>
</table>
<p>E is the last one and hangs on 6 ropes. Remember that number. Then tie the last two together, D and E. <b>From now on they are one boat.</b> And begin again:</p>
<table class="steps words">
<thead><tr><th>round</th><th>in this order</th><th>the last one hangs on</th></tr></thead>
<tbody>
<tr><td>1</td><td>A, B, C, D, E</td><td>6 ropes</td></tr>
<tr><td>2</td><td>A, B, C, DE</td><td class="result">3 ropes</td></tr>
<tr><td>3</td><td>A, B, CDE</td><td>6 ropes</td></tr>
<tr><td>4</td><td>A, BCDE</td><td>7 ropes</td></tr>
</tbody>
</table>
<p>The smallest number is 3. So the boats come apart between A, B, C and D, E. No single boat hangs on so few:</p>
<img src="img/cut.svg" alt="the same five boats; D and E are blue, and the two ropes between C and D and the one between A and E are orange and dashed"/>

<h3 id="why-tie-together">Why May You Tie Them Together?</h3>
<p>The last two in the first round are D and E. What you know then is that you can't separate those two more cheaply than with 6 ropes. We'll see in a moment why. So there are two cases:</p>
<ul>
<li><b>At the weakest place D and E are separated.</b> Then it costs 6, and you have found it already.</li>
<li><b>At the weakest place they stay together.</b> Then it does no harm to tie them together.</li>
</ul>
<p>So in each round you lose nothing, and there is one boat fewer. With five boats you are done after four rounds.</p>

<h3 id="why-the-lemma-holds">Why Is the Last One So Cheap?</h3>
<p>Somebody says he can separate D and E more cheaply, with another line right through the boats. Go through the boats in the order in which they were fetched. Look only at those that lie on the other side of the line from the one just before.</p>
<p><b>The first one of them.</b> All before it lie on the other side. So the line has to cut all its ropes to them.</p>
<p><b>The next one.</b> When the first was fetched, this one was still waiting. So it had no more ropes to the old ones than the first, and those have been counted. And all its ropes to the boats fetched since then go across the line, and they are new.</p>
<p>So it goes on up to the last boat, for that one lies on the other side. So his line costs at least as much as all the ropes of E.</p>
<p>And what do you save? Five boats can be divided in 15 ways. With twenty it is already 524,287. Here 19 rounds are enough, and in each you go through the boats a few times. Even with a hundred boats that makes fewer than a million steps.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is whether you know who is to be separated:</p>
<ul>
<li><b>Anywhere, no matter where.</b> Take this.</li>
<li><b>Two are given,</b> such as a spring and a town. Then look at how much <a href="../dinic/index.html">can flow through</a>. That is the same number.</li>
<li><b>For any two boats.</b> A <a href="../gomory-hu/index.html">single tree</a> tells you for all of them.</li>
<li><b>You are allowed to try your luck.</b> Tie together <a href="../karger-min-cut/index.html">two at random</a> again and again. That is even shorter to write.</li>
<li><b>One-way streets.</b> Then this doesn't work.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Tie the last two together,</b> not the two with the most ropes.</p>
<p><b>Add up the ropes.</b> E has one to A and D has none, so DE has one. If both have some, the two numbers are added.</p>
<p><b>Write down who is in a bundle.</b> In the end you don't want to know only how many ropes, but also where.</p>
<p><b>No numbers below zero.</b> Otherwise the reason above isn't true any more.</p>
<p><b>With which boat do you begin?</b> It doesn't matter. The order changes, but the smallest number stays the same.</p>
<p>Mechthild Stoer and Frank Wagner published it in 1997. The weakest place is called a minimum cut in books.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>weakest_place(boats) {
  best <- infinity
  while there are two boats or more {
    fetched <- { any boat }
    while boats are waiting:
      fetch the one with the most ropes to fetched
    s, t <- the last two that were fetched
    cost <- all ropes of t
    if cost &lt; best: best <- cost, side <- all inside t
    tie t to s and add up their ropes
  }
  return best and side
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Go through the four rounds with the five boats. The blue ones are the last bundle, and the orange ropes would have to break. Then take the eight boats. Do you see the weakest place at once? With ten boats and random ropes it gets really hard.</p>
'''
demo_js = ESC + r'''

const SW_CODE = ['fetch the boats, always the one that is tied on most tightly', 'count the ropes of the last one', 'tie the last two together', 'the smallest number of all rounds is the weakest place'];
let swPlayer = null, swG = null;
const swName = v => 'ABCDEFGHIJ'[v];
function swDraw(f) {
    const { P, E } = swG, side = new Set(f.side);
    let svg = '<svg viewBox="0 0 480 240" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the boats and the ropes that would have to break">';
    E.forEach(([u, v, w]) => { const c = side.has(u) !== side.has(v); svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (c ? 'darkorange' : '#999999') + '" stroke-width="' + (c ? 2.5 : 1.2) + '"' + (c ? ' stroke-dasharray="5,3"' : '') + '/><text x="' + ((P[u][0] + P[v][0]) / 2 + 6) + '" y="' + ((P[u][1] + P[v][1]) / 2 - 4) + '" font-size="13" fill="' + (c ? 'darkorange' : 'gray') + '">' + w + '</text>'; });
    P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + (side.has(v) ? '#dde6ff' : 'white') + '" stroke="' + (side.has(v) ? 'blue' : 'black') + '" stroke-width="' + (side.has(v) ? 2 : 1) + '"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="13">' + swName(v) + '</text>');
    return svg + '</svg>';
}
function swLoad(g) {
    swG = g;
    const n = g.P.length, W = Array.from({ length: n }, () => new Array(n).fill(0));
    g.E.forEach(([u, v, w]) => { W[u][v] += w; W[v][u] += w; });
    const frames = [{ line: 0, side: [], note: 'There are ' + n + ' boats, and the numbers say how many ropes there are.' }], inside = Array.from({ length: n }, (_, v) => swName(v));
    let k = 0;
    const best = stoerWagner(W, ph => { k++; const [s, t] = ph.merge, ropes = ph.cut === 1 ? '1 rope' : ph.cut + ' ropes'; frames.push({ line: 1, side: ph.side, note: 'Round ' + k + ': ' + ph.order.map(v => inside[v]).join(', ') + '. The last one hangs on ' + ropes + '. Then ' + inside[s] + ' and ' + inside[t] + ' are tied together.' }); inside[s] += inside[t]; });
    frames.push({ line: 3, side: best.side, note: 'The weakest place: ' + best.side.slice().sort((a, b) => a - b).map(swName).join(', ') + (best.side.length === 1 ? ' hangs' : ' hang') + ' on ' + (best.weight === 1 ? '1 rope' : best.weight + ' ropes') + '.' });
    if (!swPlayer) swPlayer = new Player(document.getElementById('swplayer'), { code: SW_CODE, frames: [], draw: swDraw });
    swPlayer.load(frames);
    swPlayer.go(1e9);
}
function swBoats() { swLoad({ P: [[180, 195], [60, 120], [210, 45], [400, 55], [390, 185]], E: [[0, 1, 4], [1, 2, 3], [0, 2, 2], [2, 3, 2], [3, 4, 5], [0, 4, 1]] }); }
function swPaper() {
    const E = [[1, 2, 2], [1, 5, 3], [2, 3, 3], [2, 5, 2], [2, 6, 2], [3, 4, 4], [3, 7, 2], [4, 7, 2], [4, 8, 2], [5, 6, 3], [6, 7, 1], [7, 8, 3]].map(([u, v, w]) => [u - 1, v - 1, w]);
    const P = [[60, 50], [180, 50], [300, 50], [420, 50], [60, 170], [180, 170], [300, 170], [420, 170]];
    swLoad({ P, E });
}
function swRandom() {
    const n = 10, P = Array.from({ length: n }, (_, i) => [240 + 190 * Math.cos(2 * Math.PI * i / n), 115 + 95 * Math.sin(2 * Math.PI * i / n)]), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.35) E.push([u, v, 1 + Math.floor(Math.random() * 6)]);
    swLoad({ P, E });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="swBoats()">Five boats</button>
  <button onClick="swPaper()">Eight boats</button>
  <button onClick="swRandom()">Ten at random</button>
  <div id="swplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/263867.263872">A Simple Min-Cut Algorithm</a> - Stoer and Wagner (1997), with the example graph.</li>',
 '<li><a href="../karger-min-cut/index.html">Karger\'s Min Cut</a> - the randomised way to the same answer.</li>',
 '<li><a href="../gomory-hu/index.html">Gomory-Hu Trees</a> - minimum cuts between every pair of vertices.</li>',
]
page('stoer-wagner/index.html', 'Stoer-Wagner Minimum Cut', body, 'cores/stoer-wagner.js', demo_js, demo_html, 'swBoats();', further)
