import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are visiting an old town where all streets are one-way. You drive somewhere in the morning. Will you get back to your hotel in the evening?</p>
<p>Not from everywhere. Some places you can only leave, others you can only reach. But there are groups of places where you can drive around as you like, and you always come back. Which places belong to such a group?</p>
<p>You could try every place with every other one. With a million places that is hopeless. But a single drive through the town is enough, if you write down two numbers at each place.</p>
<p>The same groups hide in many things. Which cells of a spreadsheet depend on each other in a circle? Which parts of a program can't be built one after the other? Who follows whom, round and round?</p>
<p>I like it because the second number answers only one small question. How far back do I get from here?</p>

<h3 id="index-and-low-link">Eight Places</h3>
<p>Drive off at $A$. Always go on to a place where you haven't been. If there is none, go back the way you came. Number the places in the order in which you reach them, beginning with $0$.</p>
<p>For each place also write down the smallest number you can get back to from there:</p>
<table class="steps words">
<thead><tr><th>place</th><th>number</th><th>back to</th><th>how?</th></tr></thead>
<tbody>
<tr><td>A</td><td>0</td><td class="result">0</td><td></td></tr>
<tr><td>B</td><td>1</td><td>0</td><td>by way of C</td></tr>
<tr><td>C</td><td>2</td><td>0</td><td>a street leads to A</td></tr>
<tr><td>D</td><td>3</td><td class="result">3</td><td></td></tr>
<tr><td>E</td><td>4</td><td>3</td><td>by way of F</td></tr>
<tr><td>F</td><td>5</td><td>3</td><td>a street leads to D</td></tr>
<tr><td>H</td><td>6</td><td class="result">6</td><td></td></tr>
<tr><td>G</td><td>7</td><td>6</td><td>a street leads to H</td></tr>
</tbody>
</table>
<p>Look at the blue ones. At $A$, $D$ and $H$ both numbers are the same. From there you don't get any further back than to the place itself. <b>So these are the entrances of the groups.</b> Everything you found after an entrance, and that isn't in another group yet, belongs to it:</p>
<img src="img/graph.svg" alt="eight places in three frames: A, B and C in a ring, then D, E and F in a ring, then G and H; each with its two numbers; dashed streets lead back from C to A, from F to D, from G to H, and from E to G"/>

<h3 id="popping-components">When Is a Group Complete?</h3>
<p>Keep a pile. Every place you reach goes on top. If you go back from a place and its two numbers are the same, take everything off the pile, down to this place. That is one group.</p>
<p>The first one is found at $H$. $G$ and $H$ are taken off. Later you are at $D$, and $D$, $E$ and $F$ come off. In the end it is $A$, $B$ and $C$.</p>
<p>There is one thing you have to be careful about. From $E$ a street leads to $G$. $G$ has the number $7$, so you might think you should note it. But $G$ isn't on the pile any more. Its group is complete. You can drive there, but you never come back. So leave it out.</p>
<p>If you treat each group as one large place, the town becomes simple:</p>
<img src="img/condensation.svg" alt="three boxes in a row, A B C, then D E F, then G H, with arrows from left to right"/>
<p>Now there are no more circles. If there were one, its groups would be a single group. And the groups come out in a useful order. The first one is always one from which no street leads out.</p>

<h3 id="how-fast">Once through the Town</h3>
<p>You drive through each street once, and each place goes on the pile once and comes off once. So with twice as many streets it takes twice as long, and no more. For a million places and three million streets, drawn at random, it took half a second.</p>
<p>By the way, there was one huge group of $885{,}000$ places. All others were alone.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on the streets:</p>
<ul>
<li><b>One-way streets, and you want the groups.</b> Take this.</li>
<li><b>All streets go both ways.</b> Then it is much simpler. See <a href="../bfs-dfs/index.html">colouring what hangs together</a>.</li>
<li><b>Both ways, and you ask which street must never be closed.</b> The same two numbers tell you that. See <a href="../biconnected-components/index.html">bridges and cut points</a>.</li>
<li><b>"If this, then that," and you look for a contradiction.</b> Draw every "if, then" as a one-way street. If something and its opposite are in the same group, it can't be done. See <a href="../two-sat/index.html">wishes in pairs</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Only look at places on the pile.</b> It is the most common mistake to note the number of a place whose group is complete. Then groups are joined that don't belong together.</p>
<p><b>Begin again elsewhere.</b> You don't reach everything from $A$. If places are left over, start at one of them and go on with the numbers.</p>
<p><b>A long street can break your program.</b> If the function calls itself at each place, a street with a hundred thousand places is too deep. Keep the way you came in a list of your own.</p>
<p>Robert Tarjan published it in 1972. In books the groups are strongly connected components, and the second number is the low-link. There is another way, by S. Rao Kosaraju, that drives through the town twice, the second time against all the arrows. It is easier to remember and about half as fast.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>visit(v) {
  number[v] <- back[v] <- the next number
  put v on the pile
  for each street v -> w {
    if w has no number yet {
      visit(w)
      back[v] <- min(back[v], back[w])
    } else if w is on the pile {
      back[v] <- min(back[v], number[w])
    }                        # else: leave it out
  }
  if back[v] = number[v]:    # an entrance
    take everything off the pile, down to v:
      this is one group
}

for each place v without a number: visit(v)
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the streets of the eight places. Below you can drive through the town step by step. At each place you see its two numbers. Then add the street "h a" and see what becomes of the three groups.</p>
'''
demo_js = ESC + r'''

const SCC_CODE = ['reach v: give it the next number, put it on the pile', '  a street to a new place w: drive there', '  a street to w on the pile: you get back to its number', '  a street to w in a complete group: leave it out', '  back from w: what w reaches, v reaches too', '  both numbers of v are the same: a group is complete'];
let sccPlayer = null;
function sccDrawStep(f) {
    const { names, edges } = sccPlayer, n = names.length, W = 420, cx = W / 2, cy = 170, R = 135, r = 19;
    const palette = ['#2a8a2a', 'blue', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy'];
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="420" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs><marker id="sccstep" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    edges.forEach(([u, v]) => {
        if (u === v) return;
        const [x1, y1] = P[u], [x2, y2] = P[v], d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, on = (u === f.v && v === f.w) || (u === f.w && v === f.v && (f.line === 1 || f.line === 4));
        svg += '<line x1="' + (x1 + ux * r) + '" y1="' + (y1 + uy * r) + '" x2="' + (x2 - ux * r) + '" y2="' + (y2 - uy * r) + '" stroke="' + (on ? 'red' : 'gray') + '" stroke-width="' + (on ? 2.5 : 1) + '" marker-end="url(#sccstep)"/>';
    });
    names.forEach((s, i) => {
        const c = f.comp[i] >= 0 ? palette[f.comp[i] % palette.length] : 'black', cur = i === f.v;
        svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="' + (f.index[i] >= 0 && f.comp[i] < 0 ? '#eef2ff' : 'white') + '" stroke="' + (cur ? 'red' : c) + '" stroke-width="' + (cur ? 3 : 1.5) + '"/>';
        svg += '<text x="' + P[i][0] + '" y="' + (P[i][1] - 2) + '" text-anchor="middle" font-size="14" fill="' + c + '">' + escapeHtml(s) + '</text>';
        if (f.index[i] >= 0) svg += '<text x="' + P[i][0] + '" y="' + (P[i][1] + 12) + '" text-anchor="middle" font-size="10" fill="gray">' + f.index[i] + '/' + f.low[i] + '</text>';
    });
    svg += '<text x="10" y="370" font-size="14" fill="black">pile: ' + (f.stack.length ? f.stack.map(v => escapeHtml(names[v])).join(' ') : '(empty)') + '</text>';
    return svg + '</svg>';
}


// the question before a step (player.js)
function sccAsk(f, g) {
    const ends = g.line === 5, v = ends ? g.v : g.w, nm = escapeHtml(String(sccPlayer.names[v]));
    if (!ends && (g.line !== 4 || (f.line === 5 && f.v === v))) return null;
    return { q: 'All streets of ' + nm + ' are done. Its number is ' + f.index[v] + ', and from there you get back to ' + f.low[v] + '. Is a group complete?', a: ['yes', 'no'], right: ends ? 0 : 1,
        why: ends ? 'From here you don’t get further back than to ' + nm + ' itself, so everything above it on the pile belongs to it.' : 'From here a way leads back to a place with a smaller number, and it belongs to the same group.' };
}

function sccRun() {
    const names = [], id = {}, edges = [];
    const vid = s => { if (!(s in id)) { id[s] = names.length; names.push(s); } return id[s]; };
    document.getElementById('sccedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+|->/).filter(Boolean)).forEach(p => {
        if (p.length === 1) vid(p[0]); else if (p.length === 2) edges.push([vid(p[0]), vid(p[1])]);
    });
    const n = names.length, adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v]) => adj[u].push(v));
    const { comps, index, low } = tarjanSCC(n, adj), { id: cid } = condensation(n, adj, comps);
    if (!sccPlayer) sccPlayer = new Player(document.getElementById('sccplayer'), { code: SCC_CODE, frames: [], draw: sccDrawStep, ask: sccAsk });
    sccPlayer.names = names; sccPlayer.edges = edges;          // read by sccDrawStep
    sccPlayer.load(tarjanSteps(n, adj, v => names[v]));
    const palette = ['red', 'blue', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'olive', 'navy'];
    const col = v => comps[cid[v]].length > 1 ? palette[cid[v] % palette.length] : 'gray';
    const W = 420, cx = W / 2, cy = 190, R = 150, r = 15;
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="60%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs><marker id="sccarr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>';
    edges.forEach(([u, v]) => {
        if (u === v) return;
        const [x1, y1] = P[u], [x2, y2] = P[v], d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d;
        const same = cid[u] === cid[v];
        svg += '<line x1="' + (x1 + ux * r) + '" y1="' + (y1 + uy * r) + '" x2="' + (x2 - ux * r) + '" y2="' + (y2 - uy * r) + '" stroke="' + (same ? col(u) : 'black') + '" stroke-width="' + (same ? 2 : 1) + '" marker-end="url(#sccarr)"/>';
    });
    names.forEach((s, i) => svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="white" stroke="' + col(i) + '" stroke-width="2"/><text x="' + P[i][0] + '" y="' + (P[i][1] + 4) + '" text-anchor="middle" font-size="12" fill="' + col(i) + '">' + escapeHtml(s) + '</text>');
    svg += '</svg>';
    const rows = comps.map((c, i) => '<tr><td>' + (i + 1) + '</td><td style="color: ' + col(c[0]) + ';">' + c.map(v => escapeHtml(names[v])).sort().join(', ') + '</td><td>' + escapeHtml(names[c[c.length - 1]]) + '</td></tr>').join('');
    const il = names.map((s, i) => escapeHtml(s) + ' ' + index[i] + '/' + low[i]).join(', ');
    document.getElementById('sccout').innerHTML = svg + '<p>' + n + ' places and ' + edges.length + ' one-way streets make ' + comps.length + (comps.length === 1 ? ' group' : ' groups') + '. The two numbers are ' + il + '.</p><table class="trace"><tr><th>found</th><th>group</th><th>entrance</th></tr>' + rows + '</table>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="sccedges" rows="4" cols="52">a b, b c, c a, c d, d e, e f, f d, e g, g h, h g, f h</textarea><br/>
  <button onClick="sccRun()">Find the groups</button>
  <div id="sccout"></div>
  <div id="sccplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), the original paper, which also covers biconnected components.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0898-1221(81)90008-0">A Strong-Connectivity Algorithm and Its Applications in Data Flow Analysis</a> - Sharir (1981), the two-pass algorithm usually credited to Kosaraju and Sharir.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0020-0190(00)00051-X">Path-Based Depth-First Search for Strong and Biconnected Components</a> - Gabow (2000), a variant with two stacks and no low-links.</li>',
]
page('tarjan-scc/index.html', "Tarjan's Strongly Connected Components", body, 'cores/tarjan-scc.js', demo_js, demo_html, 'sccRun();', further)
