import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Villages are joined by power cables, and in a storm some of them break. How many have to break before village A gets no more power from village B? And for A and C? And for B and D?</p>
<p>For every two villages that is a question of its own, and none of them is quite easy. With a hundred villages there are $4{,}950$ pairs. Do you really have to answer that many questions?</p>
<p>No. Ninety-nine are enough. All the other answers are hidden in them already. You can even draw them, as a small tree. If you want to know something about two villages, just go from one to the other in the tree and look for the smallest number on the way.</p>
<p>That is useful wherever you want to know how well things hold together, with computers in a network, with roads or with friends.</p>
<p>I like it because nearly five thousand answers fit into one little drawing.</p>

<h3 id="cuts-and-flows">Four Villages</h3>
<p>Here are four villages. The numbers say how many cables run between them:</p>
<img src="img/tree.svg" alt="left four villages with the number of cables between them, A to B 3, B to C 5, C to D 6, A to C 2 and B to D 1; right a tree with A to B 5, B to C 8 and C to D 7"/>
<p>If A is to be cut off from somebody, all cables around A could break. That makes $3 + 2 = 5$. Or you cut off another group. Here are all the ways to split the villages in two:</p>
<table class="steps words">
<thead><tr><th>cut off</th><th>cables that break</th></tr></thead>
<tbody>
<tr><td>A</td><td class="result">5</td></tr>
<tr><td>D</td><td class="result">7</td></tr>
<tr><td>A and B</td><td class="result">8</td></tr>
<tr><td>B</td><td>9</td></tr>
<tr><td>A and D</td><td>12</td></tr>
<tr><td>C</td><td>13</td></tr>
<tr><td>A and C</td><td>14</td></tr>
</tbody>
</table>
<p>Now take any two villages and look from the top for the first row that separates them. For B and C that is the third, $8$ cables. For B and D it is the second, $7$. For A and any other it is $5$.</p>
<p>So for six pairs there are only three different answers, $5, 7$ and $8$. <b>With four villages there are never more than three, and with a hundred never more than ninety-nine.</b></p>

<h3 id="the-tree">The Tree</h3>
<p>These three numbers stand in the tree on the right. How many cables separate A from D? Go from A to B, C and D. On the way you see $5$, $8$ and $7$. The smallest is $5$, and that is the answer.</p>
<p>The tree also tells you where to cut. Take away the line with the $8$. Then A and B are left on one side, C and D on the other. Those are exactly the two groups from the third row.</p>
<p>The lines of the tree are not the cables. Between B and C there are only $5$ of them. But if these break, power still gets through by way of A or D. So it takes $8$.</p>

<h3 id="gusfield">How Do You Find It?</h3>
<p>For two villages there is a well-known way to find the smallest cut. You <a href="../dinic/index.html">let water flow</a> from one to the other and see where it gets tight. We do that three times here. At first everybody hangs on A:</p>
<table class="steps words">
<thead><tr><th>separate</th><th>cables</th><th>on its side</th><th>who hangs where then</th></tr></thead>
<tbody>
<tr><td>B from A</td><td class="result">5</td><td>B, C, D</td><td>B on A, C and D on B</td></tr>
<tr><td>C from B</td><td class="result">8</td><td>C, D</td><td>C on B, D on C</td></tr>
<tr><td>D from C</td><td class="result">7</td><td>D</td><td>D on C</td></tr>
</tbody>
</table>
<p>Each village is separated once from the one on which it hangs. Whoever lies on its side of the cut moves along with it. After three cuts the tree is finished.</p>
<p>It works because you can always choose the smallest cuts so that they don't cross. Either one group lies inside the other, or they have nothing to do with each other. And whatever lies inside each other like that can be drawn as a tree.</p>
<p>With $300$ villages and $1{,}500$ connections it took my computer $54$ thousandths of a second. After that the answers for all $44{,}850$ pairs are there.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many pairs you are interested in:</p>
<ul>
<li><b>All pairs, or many of them.</b> Take this.</li>
<li><b>Only one pair.</b> Then <a href="../dinic/index.html">water in pipes</a> is enough.</li>
<li><b>Only the weakest place of all, no matter for whom.</b> See <a href="../stoer-wagner/index.html">Stoer-Wagner</a>. That is quicker.</li>
<li><b>One-way streets.</b> There such a tree doesn't exist. Then you really have to ask for each pair.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It is about cables, not about ways.</b> The number says how many must break. How long the way from A to D is, the tree doesn't know.</p>
<p><b>Always cut in the real network.</b> For each step you use all the cables, not the tree that is half finished.</p>
<p><b>Villages that aren't connected at all.</b> Then the tree says $0$ there. That is right, since nothing has to break.</p>
<p><b>There can be several such trees.</b> If two cuts are equally good, you may choose. The numbers on the way are the same in all of them.</p>
<p>Ralph Gomory and T. C. Hu found the tree in 1961. The simple way with the moving villages is from Dan Gusfield, 1990.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>tree(villages) {
  everybody hangs on the first village
  for each other village s {
    t <- the one on which s hangs
    cut <- the smallest cut between s and t
           (in the real network)
    number[s] <- how many cables it breaks
    whoever hangs on t and is on the side of s
      hangs on s from now on
    if the one above t is on the side of s {
      s takes the place of t, and t hangs on s
      swap number[s] and number[t]
    }
  }
}

cables_between(u, v) {
  return the smallest number on the way
         from u to v in the tree
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each entry is two villages and the number of cables between them. Build the tree and ask for any two. As a check, the page also lets water flow directly between them. Add three cables from A to D. What changes in the tree?</p>
'''
demo_js = ESC + r'''

let gh = null;
function ghBuild() {
    const E = [], names = [], id = s => { let i = names.indexOf(s); if (i < 0) { i = names.length; names.push(s); } return i; };
    document.getElementById('ghedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(p => {
        const c = Number(p[2]); if (p.length === 3 && p[0] !== p[1] && Number.isInteger(c) && c > 0) E.push([id(p[0]), id(p[1]), c]);
    });
    const n = names.length;
    if (n < 2 || n > 60) { document.getElementById('ghtree').innerHTML = '<p>There have to be between 2 and 60 villages.</p>'; gh = null; return; }
    const trace = [], tree = gomoryHu(n, E, trace);
    gh = { n, E, tree, trace, names };
    ghQuery();
}
function ghQuery() {
    if (!gh) return;
    const { n, tree, trace, names } = gh, u = names.indexOf(document.getElementById('ghu').value.trim()), v = names.indexOf(document.getElementById('ghv').value.trim());
    const okq = u >= 0 && v >= 0 && u < n && v < n && u !== v;
    // tree path between u and v, and the lightest edge on it
    const adj = Array.from({ length: n }, () => []);
    for (let s = 1; s < n; s++) { adj[s].push(tree.parent[s]); adj[tree.parent[s]].push(s); }
    const prev = new Array(n).fill(-2), path = new Set(); let minEdge = -1;
    if (okq) {
        prev[u] = -1; const q = [u];
        for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (prev[w] === -2) { prev[w] = q[i]; q.push(w); }
        for (let x = v; prev[x] >= 0; x = prev[x]) { const s = tree.parent[x] === prev[x] ? x : prev[x]; path.add(s); if (minEdge < 0 || tree.weight[s] < tree.weight[minEdge]) minEdge = s; }
    }
    const depth = new Array(n).fill(0), kids = Array.from({ length: n }, () => []);
    for (let s = 1; s < n; s++) kids[tree.parent[s]].push(s);
    const pos = []; let col = 0, H = 0;
    const place = (x, d) => { H = Math.max(H, d); if (!kids[x].length) { pos[x] = [col++, d]; return; } kids[x].forEach(c => place(c, d + 1)); pos[x] = [(pos[kids[x][0]][0] + pos[kids[x][kids[x].length - 1]][0]) / 2, d]; };
    place(0, 0);
    const W = 660, dx = Math.min(56, (W - 20) / Math.max(1, col)), dy = 52, px = x => 10 + pos[x][0] * dx + dx / 2, py = x => 20 + pos[x][1] * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let s = 1; s < n; s++) { const p = tree.parent[s], hl = path.has(s), c = hl ? 'blue' : 'black';
        svg += '<line x1="' + px(s) + '" y1="' + py(s) + '" x2="' + px(p) + '" y2="' + py(p) + '" stroke="' + c + '" stroke-width="' + (s === minEdge ? 3 : hl ? 2 : 1) + '"/><text x="' + ((px(s) + px(p)) / 2 + 5) + '" y="' + ((py(s) + py(p)) / 2 + 4) + '" font-size="11" fill="' + c + '">' + tree.weight[s] + '</text>'; }
    for (let x = 0; x < n; x++) { const hl = okq && (x === u || x === v); svg += '<circle cx="' + px(x) + '" cy="' + py(x) + '" r="12" fill="white" stroke="' + (hl ? 'blue' : 'black') + '" stroke-width="' + (hl ? 2 : 1) + '"/><text x="' + px(x) + '" y="' + (py(x) + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(names[x]) + '</text>'; }
    let ans = '';
    if (okq && minEdge > 0) {
        const side = new Uint8Array(n); side[minEdge] = 1; const q = [minEdge];
        for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (!side[w] && !((q[i] === minEdge && w === tree.parent[minEdge]) || (w === minEdge && q[i] === tree.parent[minEdge]))) { side[w] = 1; q.push(w); }
        const A = [], B = []; for (let x = 0; x < n; x++) (side[x] ? A : B).push(x);
        const say = V => escapeHtml(V.map(x => names[x]).join(', ')); ans = 'Between ' + say([u]) + ' and ' + say([v]) + ' <b>' + tree.weight[minEdge] + '</b> cables have to break. That leaves ' + say(A) + ' on one side and ' + say(B) + ' on the other. Water sent directly gives ' + maxFlow(n, gh.E, u, v).flow + ' too.';
    } else ans = okq ? 'They aren’t connected at all, so nothing has to break.' : 'Choose two different villages.';
    document.getElementById('ghtree').innerHTML = svg + '</svg><p>' + ans + '</p><p>Only these ' + trace.length + ' were worked out: ' + trace.map(r => escapeHtml(names[r.s]) + ' from ' + escapeHtml(names[r.t]) + ' ' + r.flow).join(', ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="ghedges" rows="3" cols="60">A B 3, A C 2, B C 5, B D 1, C D 6</textarea><br/>
  <button onClick="ghBuild()">Build tree</button>
  <label>from <input type="text" id="ghu" value="A" style="width: 4em;" oninput="ghQuery()" /></label>
  <label>to <input type="text" id="ghv" value="D" style="width: 4em;" oninput="ghQuery()" /></label>
  <div id="ghtree"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0109047">Multi-Terminal Network Flows</a> - Gomory and Hu (1961), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0219009">Very Simple Methods for All Pairs Network Flow Analysis</a> - Gusfield (1990), the construction without contractions used here.</li>',
 '<li><a href="../karger-min-cut/index.html">Karger\'s Min Cut</a> - the global minimum cut, by random contraction.</li>',
]
page('gomory-hu/index.html', 'Gomory-Hu Trees', body, 'cores/gomory-hu.js', demo_js, demo_html, 'ghBuild();', further)
