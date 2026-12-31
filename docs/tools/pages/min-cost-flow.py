import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A factory sends lorries to a shop. There are several roads. Each of them costs a toll, and only so many lorries may use it. How do you get all the goods there as cheaply as possible?</p>
<p>The first lorry is easy. It takes the cheapest way. But then the second one comes, and one of the roads is full. Should the first one have gone another way? If you have to think of all lorries at once from the start, it gets terribly complicated.</p>
<p>Here is a way that needn't do that. Send one lorry after the other, always the cheapest way. But <b>allow it to change what has been decided before.</b> For that there is a refund.</p>
<p>Many things can be solved in this way that have nothing to do with roads. Who does which job? Which aeroplane flies where? Which photos belong to the same person?</p>
<p>I like it because you never have to regret a decision. Taking it back is part of the plan.</p>

<h3 id="cheapest-paths-first">Two Lorries</h3>
<p>There are two places on the way from the factory F to the shop S, called A and B. Each road takes only one lorry. The tolls are 1 or 5:</p>
<table class="steps words">
<thead><tr><th>road</th><th>toll</th></tr></thead>
<tbody>
<tr><td>F to A</td><td>1</td></tr>
<tr><td>A to B</td><td>1</td></tr>
<tr><td>B to S</td><td>1</td></tr>
<tr><td>F to B</td><td>5</td></tr>
<tr><td>A to S</td><td>5</td></tr>
</tbody>
</table>
<p>The first lorry goes F, A, B, S. That costs $1 + 1 + 1 = 3$, and nothing is cheaper.</p>
<p>Now the second one. It can go from F to B for 5. But from there the road to S is taken. It is stuck.</p>
<p>Unless the first lorry goes another way. It drives to A as before, but from there directly to S. Then the road from B to S is free. For the second lorry that looks as if it were driving <b>backwards</b> along the road from A to B. And because nobody needs this road any more, its toll is paid back:</p>
<table class="steps words">
<thead><tr><th>second lorry</th><th>costs</th></tr></thead>
<tbody>
<tr><td>F to B</td><td>5</td></tr>
<tr><td>B back to A</td><td>−1</td></tr>
<tr><td>A to S</td><td>5</td></tr>
<tr><td>together</td><td class="result">9</td></tr>
</tbody>
</table>
<p>So both together cost $3 + 9 = 12$. Look at what is really on the roads in the end. One lorry goes F, A, S for 6, and the other F, B, S for 6. That makes 12 as well.</p>
<img src="img/network.svg" alt="the roads twice; on the left the first lorry goes from F over A and B to S; on the right, after the second one, the road between A and B is empty, and one lorry goes over A and the other over B"/>

<h3 id="why-it-is-the-cheapest">Is That Really the Cheapest?</h3>
<p>Yes, and at every step. After the first lorry you have the cheapest plan for one, after the second one the cheapest plan for two, and so on.</p>
<p>You can check it for any plan. Look whether you could go round in a circle somewhere, over free roads and backwards over used ones, and get money back in the end. If there is such a circle, the plan can be improved. If there isn't, nothing is cheaper. And if you always take the cheapest way, no such circle ever comes about.</p>
<p>If a road has room for several lorries, you send as many at once as fit on the whole way. That saves many steps.</p>

<h3 id="potentials">How Do You Find the Cheapest Way?</h3>
<p>For cheapest ways there is a good method, <a href="../dijkstra/index.html">Dijkstra's</a>. But it only works if no road pays you money. And here the way back does.</p>
<p>There is a trick for that. Remember for each place how much it has cost so far to get there from F. For a road from A to B look only at the <em>difference</em>. How much more does this road cost than the best way to B that we know? This number is never below zero. And the cheapest way stays the cheapest, because for every way from F to S the same amount is taken away.</p>
<p>So you can use the quick method again and again. For 60 workers and 60 jobs it has to run just 60 times.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether the price matters:</p>
<ul>
<li><b>As much as possible, and as cheaply as possible.</b> Take this.</li>
<li><b>As much as possible, whatever it costs.</b> Then <a href="../dinic/index.html">Dinic</a> is much quicker.</li>
<li><b>Only a single lorry.</b> Then it is simply the cheapest way, and Dijkstra is enough.</li>
<li><b>Each worker gets exactly one job.</b> That works here too. But for large tables the <a href="../hungarian/index.html">Hungarian method</a> is quicker.</li>
<li><b>There are other conditions as well,</b> such as "at most three lorries a day in all". Then it is a case for <a href="../simplex/index.html">linear programming</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Lay both directions for each road.</b> The way back has no room at first, and its price is the same with a minus. When a lorry goes there, the way back gets room for one.</p>
<p><b>Are there roads that pay you from the start?</b> Then the first search has to be a different one, such as <a href="../bellman-ford/index.html">Bellman-Ford</a>. After that you can go on as here.</p>
<p><b>Whole lorries stay whole.</b> If all limits are whole numbers, so is the result. Nobody gets half a job.</p>
<p><b>Many units and small steps.</b> If a million litres are to flow and only one fits at a time, it takes long. For that there are methods with large steps first.</p>
<p>In books this is called minimum-cost flow, and the way through it successive shortest paths.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cheapest_plan(roads, F, S, lorries) {
  add to each road a way back: no room, price minus
  height[v] <- 0 for each place
  while lorries are left {
    d <- cheapest ways from F to all places, where
         a road u to v costs
         price + height[u] - height[v]
    if S can't be reached: stop, no more fit
    height[v] <- height[v] + d[v] for each place
    n <- as many lorries as fit on the way to S
    send n of them along it
        (a road loses room, its way back gains it)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the two lorries. Where does the second one drive backwards? Then take the larger map, where roads have room for several lorries, and send four, seven or ten. Below, six workers get six jobs in the same way.</p>
'''
demo_js = ESC + r'''

const MC_CODE = ['no lorry has left yet', 'look for the cheapest way that still has room', 'send as many lorries along it as fit', 'all are there, or no more fit'];
const MC_MAPS = [{ N: ['F', 'A', 'B', 'S'], P: [[60, 120], [280, 36], [280, 204], [500, 120]], E: [[0, 1, 1, 1], [0, 2, 1, 5], [1, 2, 1, 1], [1, 3, 1, 5], [2, 3, 1, 1]] },
    { N: ['F', 'A', 'B', 'C', 'S'], P: [[50, 120], [200, 40], [200, 200], [360, 120], [500, 120]], E: [[0, 1, 3, 1], [0, 2, 2, 4], [1, 2, 2, 1], [1, 3, 2, 5], [2, 3, 3, 1], [2, 4, 1, 6], [3, 4, 4, 2]] }];
let MC_N, MC_P, MC_E;
let mcPlayer = null;
function mcDraw(f) {
    const on = new Set(f.path || []);
    let svg = '<svg viewBox="0 0 560 240" width="560" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the roads and the lorries on them">';
    svg += '<defs><marker id="mcarrow" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    MC_E.forEach(([u, v, c, w], k) => {
        const [x1, y1] = MC_P[u], [x2, y2] = MC_P[v], L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, fl = f.flows[k], hot = on.has(k);
        let nx = -uy, ny = ux; if (ny > 0 || (ny === 0 && nx > 0)) { nx = -nx; ny = -ny; }
        svg += '<line x1="' + (x1 + 18 * ux) + '" y1="' + (y1 + 18 * uy) + '" x2="' + (x2 - 19 * ux) + '" y2="' + (y2 - 19 * uy) + '" stroke="' + (hot ? 'darkorange' : fl ? 'blue' : 'gray') + '" stroke-width="' + (hot ? 3 : 1 + fl) + '" marker-end="url(#mcarrow)"/>';
        svg += '<text x="' + ((x1 + x2) / 2 + (ux && uy ? 46 : 0) * nx + (ux ? 0 : 52)) + '" y="' + ((y1 + y2) / 2 + (ux ? 16 : 0) * ny + 4) + '" text-anchor="middle" font-size="14" fill="' + (fl ? 'blue' : 'gray') + '">' + fl + ' of ' + c + ', toll ' + w + '</text>';
    });
    MC_P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="17" fill="white" stroke="black"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="15">' + MC_N[v] + '</text>');
    return svg + '</svg>';
}
function mcRun() {
    ({ N: MC_N, P: MC_P, E: MC_E } = MC_MAPS[+document.getElementById('mcmap').value]);
    const want = Math.max(1, parseInt(document.getElementById('mcf').value, 10) || 1), F = new MinCostFlow(MC_N.length), ids = MC_E.map(([u, v, c, w]) => F.addEdge(u, v, c, w));
    const flows = () => ids.map(e => F.flowOn(e)), edgeOf = new Map(ids.map((e, k) => [e, k]));
    const frames = [{ line: 0, flows: flows(), note: want + (want === 1 ? ' lorry wants' : ' lorries want') + ' to go from F to S.' }];
    const r = F.run(0, MC_N.length - 1, want, p => {
        const path = p.edges.map(e => edgeOf.has(e) ? edgeOf.get(e) : edgeOf.get(e ^ 1)), names = [0].concat(p.edges.map(e => F.to[e])).map(v => MC_N[v]).join(', ');
        frames.push({ line: 1, flows: frames[frames.length - 1].flows, path, note: 'The cheapest way with room is ' + names + ' for ' + p.unitCost + '.' + (p.edges.some(e => !edgeOf.has(e)) ? ' On one of the roads it goes backwards and gets a refund.' : '') });
        frames.push({ line: 2, flows: flows(), path, note: p.push + (p.push > 1 ? ' lorries go' : ' lorry goes') + ' this way. So far that makes ' + p.flow + ' for ' + p.cost + '.' });
    });
    frames.push({ line: 3, flows: flows(), note: r.flow < want ? 'No way has any room left. Only ' + r.flow + ' lorries fit, for ' + r.cost + '.' : 'All ' + r.flow + ' are there for ' + r.cost + '. It can’t be done for less.' });
    if (!mcPlayer) mcPlayer = new Player(document.getElementById('mcplayer'), { code: MC_CODE, frames: [], draw: mcDraw });
    mcPlayer.load(frames);
    mcPlayer.go(1e9);
}
function mcAssign() {
    const n = 6, c = Array.from({ length: n }, () => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 20))), r = assignmentByFlow(c), m = new Map(r.match.map(([i, j]) => [i, j]));
    document.getElementById('mcaout').innerHTML = '<table class="trace"><tr><th></th>' + c.map((_, j) => '<th>job ' + (j + 1) + '</th>').join('') + '</tr>' + c.map((row, i) => '<tr><td>worker ' + (i + 1) + '</td>' + row.map((x, j) => '<td' + (m.get(i) === j ? ' style="color: blue; font-weight: bold;"' : '') + '>' + x + '</td>').join('') + '</tr>').join('') + '</table><p>The blue jobs cost <b>' + r.cost + '</b> together, and it can’t be done for less. For that a cheapest way was looked for ' + n + ' times.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>map <select id="mcmap" onchange="document.getElementById('mcf').value = this.value === '0' ? 2 : 4; mcRun();"><option value="0" selected>two places</option><option value="1">three places</option></select></label>
  <label>lorries <input type="number" id="mcf" value="2" min="1" max="10" style="width: 4em;" oninput="mcRun()" /></label>
  <div id="mcplayer"></div>
  <button onClick="mcAssign()">Other prices for the jobs</button>
  <div id="mcaout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321694.321699">Theoretical Improvements in Algorithmic Efficiency for Network Flow Problems</a> - Edmonds and Karp (1972), shortest augmenting paths with potentials.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/graph/min_cost_flow.html">Minimum-cost flow</a> - cp-algorithms, successive shortest paths in code.</li>',
 '<li><a href="../hungarian/index.html">Hungarian Algorithm</a> - the assignment problem by potentials directly.</li>',
 '<li><a href="../dinic/index.html">Dinic\'s Maximum Flow</a> - the maximum flow, without costs.</li>',
]
page('min-cost-flow/index.html', 'Minimum-Cost Flow', body, 'cores/min-cost-flow.js', demo_js, demo_html, 'mcRun(); mcAssign();', further)
