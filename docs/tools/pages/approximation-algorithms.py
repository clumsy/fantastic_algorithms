import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A museum has corridors, and where they meet there are corners. A guard at a corner can watch every corridor that starts there. You want to watch all of them with as few guards as possible.</p>
<p>For a small museum you try a bit and find the best plan. For a large one nobody knows how to do that. The best computer could work on it for centuries.</p>
<p>Would you take a plan that is ready in a second, if I could prove that it needs at most twice as many guards as the best one? The odd thing is that I can prove that without knowing the best one.</p>
<p>You meet such questions wherever something has to be covered with few things. Which of your tests are enough to check every part of the program? Where do you put masts so that every village has a signal?</p>
<p>I like it because you can say how good your answer is, although nobody has ever seen the right one.</p>

<h3 id="vertex-cover-from-a-matching">Eight Corners, Ten Corridors</h3>
<p>Go through the corridors in any order. If nobody watches a corridor yet, put a guard at <em>both</em> ends. If someone does, go on:</p>
<img src="img/museum.svg" alt="a museum with eight corners A to H and ten corridors; the corridors BF, CD and GH are red, and guards stand at both ends of each"/>
<table class="steps">
<thead><tr><th>corridor</th><th>watched?</th><th>new guards</th></tr></thead>
<tbody>
<tr><td>BF</td><td>no</td><td class="result">B and F</td></tr>
<tr><td>AB, BC</td><td>yes, by B</td><td></td></tr>
<tr><td>CD</td><td>no</td><td class="result">C and D</td></tr>
<tr><td>DE, EF, FA, FG</td><td>yes</td><td></td></tr>
<tr><td>GH</td><td>no</td><td class="result">G and H</td></tr>
<tr><td>HE</td><td>yes, by H</td><td></td></tr>
</tbody>
</table>
<p>That makes six guards. The best plan has four, at $B$, $D$, $F$ and $H$.</p>
<p><b>Why can it never be more than twice as many?</b> Look at the three red corridors. No two of them share a corner. So every plan in the world needs a different guard for each of them, and that makes at least three. We have two for each. So we have at most twice as many as the best plan.</p>
<p><b>Both ends seems wasteful.</b> Why not only one? Because you might take the wrong one each time. Think of a hall with $100$ corridors that lead off like the rays of a star. One guard in the middle is enough. If you always take the outer end, you need $100$. With both ends, the right one is always among them.</p>

<h3 id="greedy-set-cover">Masts for Fourteen Villages</h3>
<p>Fourteen villages lie in two rows of seven. There are five places for a mast. North reaches the whole upper row, and South the whole lower row. West, Middle and East reach villages in both rows, $8$, $4$ and $2$ of them.</p>
<p>The obvious rule is to be greedy. Always build the mast that brings the most <em>new</em> villages:</p>
<table class="steps">
<thead><tr><th>mast</th><th>1st</th><th>2nd</th><th>3rd</th></tr></thead>
<tbody>
<tr><td>West</td><td class="result">8</td><td></td><td></td></tr>
<tr><td>Middle</td><td>4</td><td class="result">4</td><td></td></tr>
<tr><td>East</td><td>2</td><td>2</td><td class="result">2</td></tr>
<tr><td>North</td><td>7</td><td>3</td><td>1</td></tr>
<tr><td>South</td><td>7</td><td>3</td><td>1</td></tr>
</tbody>
</table>
<img src="img/covers.svg" alt="fourteen villages in two rows of seven; three blue blocks of eight, four and two villages are the masts that the greedy rule takes, and two dashed red rows are the best plan"/>
<p>Greedy builds three masts. North and South alone would have been enough. It lost because $8$ looked better than $7$.</p>

<h3 id="how-bad-can-greedy-be">How Bad Can Greedy Be?</h3>
<p>Say every mast costs one coin, and the villages that it brings in share the bill. For West each of eight villages pays $\frac18$. For Middle it is $\frac14$ each, and for East $\frac12$ each.</p>
<p><b>Now add up what the upper row pays.</b> Four villages pay $\frac18$, two pay $\frac14$ and one pays $\frac12$. Together that is $1.5$ coins. North would have cost them only one.</p>
<p><b>There is a limit to that.</b> Take the moment when only one village of the upper row is left. It pays at most one coin. When two were left, North would still have brought two new ones. Greedy took something at least as good, so nobody paid more than $\frac12$. When three were left it was at most $\frac13$, and so on. So a row of seven pays at most
$$1 + \tfrac12 + \tfrac13 + \tfrac14 + \tfrac15 + \tfrac16 + \tfrac17 \approx 2.59.$$</p>
<p>So greedy never needs more than $2.59$ times as many masts as the best plan. This sum grows very slowly. If the largest mast reaches $1{,}000$ villages, it is $7.5$, and for a million it is $14.4$. And that is the worst case. In practice greedy is often only a few percent off.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at what has to be covered:</p>
<ul>
<li><b>Every need has exactly two places that could serve it</b>, like a corridor with two ends. Take both ends. You are never more than twice as bad.</li>
<li><b>Things cover many needs at once</b>, like masts or tests. Take the greedy rule.</li>
<li><b>Don't be greedy with the guards.</b> To put a guard at the corner with the most open corridors looks clever, and it is often better. But there are museums where it is worse than two times, and it gets worse the larger they are.</li>
<li><b>Few choices.</b> With up to about $25$ masts try all of them, and you know the best plan.</li>
<li><b>Good answers for real money.</b> Take a solver for whole-number programs. It starts from an answer like this one, improves it, and tells you how far off it can still be.</li>
</ul>
<p><b>Can somebody find a better rule?</b> Probably not. In 1998 Uriel Feige showed that beating greedy clearly on every input would solve a whole family of hard problems much faster than anyone thinks possible. For the guards nobody has found anything clearly better than two in fifty years.</p>
<p>In books the guards are called a vertex cover, and corridors without a common corner are a <a href="../hopcroft-karp/index.html">matching</a>. The masts are called set cover. If the largest set has $d$ elements, greedy takes at most $1 + \frac12 + \cdots + \frac1d \le 1 + \ln d$ times the best.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>guards(corridors) {
  G <- nobody
  for each corridor (u, v) {
    if neither u nor v is in G:
      add both to G
  }
  return G            # at most twice the best
}

masts(villages, places) {
  open <- all villages
  M <- nothing
  while open is not empty {
    p <- the place with the most villages in open
    add p to M
    remove its villages from open
  }
  return M
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>First a museum. The guards are blue, and the red corridors are the ones that nobody watched. The orange rings are the best plan, which the page finds by trying everything. Below that are masts for a few villages, greedy against the best.</p>
'''
demo_js = ESC + r'''

function apGraph() {
    const n = 12, P = Array.from({ length: n }, (_, i) => [200 + 150 * Math.cos(2 * Math.PI * i / n), 170 + 140 * Math.sin(2 * Math.PI * i / n)]), edges = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.22) edges.push([u, v]);
    edges.sort(() => Math.random() - 0.5);
    const a = matchingVertexCover(n, edges), o = exactVertexCover(n, edges), A = new Set(a), O = new Set(o);
    const matched = new Set(); for (let k = 0; k < a.length; k += 2) matched.add(a[k] + ',' + a[k + 1]);
    let svg = '<svg viewBox="0 0 400 340" width="400" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a museum with two plans for its guards">';
    edges.forEach(([u, v]) => { const m = matched.has(u + ',' + v) || matched.has(v + ',' + u); svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (m ? 'red' : '#999999') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; });
    P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + (A.has(v) ? '#dde6ff' : 'white') + '" stroke="' + (O.has(v) ? 'darkorange' : 'black') + '" stroke-width="' + (O.has(v) ? 3 : 1) + '"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="12">' + v + '</text>');
    document.getElementById('apg').innerHTML = svg + '</svg><p>' + edges.length + ' corridors. The fast rule posts <b>' + a.length + '</b> guards (blue). The best plan needs <b>' + o.length + '</b> (orange rings)' + (o.length ? ', so it takes ' + (a.length / o.length).toFixed(2) + ' times as many' : '') + '.</p>';
}
function apSets() {
    const ne = 16, m = 12, sets = Array.from({ length: m }, () => [...new Set(Array.from({ length: 2 + Math.floor(Math.random() * 5) }, () => Math.floor(Math.random() * ne)))].sort((a, b) => a - b));
    for (let e = 0; e < ne; e++) if (!sets.some(s => s.includes(e))) sets[Math.floor(Math.random() * m)].push(e);
    const g = greedySetCover(ne, sets), o = exactSetCover(ne, sets), d = Math.max(...sets.map(s => s.length));
    const rows = sets.map((s, i) => '<tr><td>S' + i + '</td><td style="font-family: monospace;">' + s.join(' ') + '</td><td>' + (g.includes(i) ? 'greedy #' + (g.indexOf(i) + 1) : '') + '</td><td>' + (o.includes(i) ? 'best' : '') + '</td></tr>').join('');
    document.getElementById('aps').innerHTML = '<table class="trace"><tr><th>mast</th><th>villages</th><th>greedy</th><th>best</th></tr>' + rows + '</table><p>Greedy builds <b>' + g.length + '</b> masts, the best plan <b>' + o.length + '</b>. The largest mast reaches ' + d + ' villages, so greedy can never need more than ' + harmonic(d).toFixed(2) + ' times as many.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="apGraph()">Another museum</button>
  <div id="apg"></div>
  <button onClick="apSets()">Other masts</button>
  <div id="aps"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(74)80044-9">Approximation Algorithms for Combinatorial Problems</a> - Johnson (1974), the greedy bound for set cover.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/moor.4.3.233">A Greedy Heuristic for the Set-Covering Problem</a> - Chvátal (1979), the weighted version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/285055.285059">A Threshold of ln n for Approximating Set Cover</a> - Feige (1998), why greedy is essentially optimal.</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - in bipartite graphs, a maximum matching gives the exact minimum vertex cover.</li>',
]
page('approximation-algorithms/index.html', 'Set Cover and Vertex Cover Approximations', body, 'cores/approximation-algorithms.js', demo_js, demo_html, 'apGraph(); apSets();', further)
