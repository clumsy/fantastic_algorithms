import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are in a maze with a sledgehammer. Walking is free, and breaking
through a wall costs you one swing. What is the fewest swings that get
you out?</p>
<p>0-1 BFS answers this. It is a shortest-path algorithm for graphs
whose edges all weigh $0$ or $1$. Dijkstra's algorithm works but pays
$O(\log V)$ per step for its priority queue; 0-1 BFS replaces the queue
with a double-ended queue and runs in $O(V + E)$. Such graphs are common:
besides the maze, think of switching lines
on a transit map, or flipping the fewest edge directions to reach a
target. I'm fond of it because the deque is a priority queue that only
ever needs to hold two priorities.</p>

<h3 id="the-deque">The Deque</h3>
<p>Ordinary BFS works because a queue holds vertices in order of
distance, with at most two consecutive distances present. A $0$-edge
breaks that: it reaches a vertex at the <em>same</em> distance as the
current one. So put such vertices at the <em>front</em> of the deque,
and vertices reached by a $1$-edge at the back. The deque still holds
distances $d$ and $d + 1$ in order, its front is always a closest
unsettled vertex, and each vertex is settled once.</p>
<p>Say the vertex in hand has distance $3$, and the deque holds the
distances $3, 3, 4$. A free edge leads to a vertex at distance $3$. Put
it in front: $3, 3, 3, 4$. An edge of weight $1$ leads to distance $4$.
Put it at the back: $3, 3, 3, 4, 4$. Nothing had to be sorted.</p>
<p>Here, entering a dark
cell costs $1$ and a light cell $0$, with distances from the top
left:</p>
<img src="img/grid.svg" alt="a grid of light and dark cells with the number of dark cells needed to reach each one" style="display: block; width: 45%; margin: 2em auto;"/>
<p>Every light region connected to the start has distance $0$, found
by pushing to the front; each dark wall crossed adds one. A vertex can
enter the deque twice, when a later $0$-edge improves it, so the code
skips copies of vertices already settled.</p>
<p>On a $1000 \times 1000$ grid where each cell is dark with
probability $\frac{1}{2}$, the demo's code found that reaching the far
corner needs $129$ dark cells.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>zero_one_bfs(G, s) {
  dist(v) <- infinity; dist(s) <- 0; deque <- [s]
  while deque not empty {
    u <- pop front
    if u already settled then continue; settle u
    for each edge (u, v, w) with dist(u) + w < dist(v) {
      dist(v) <- dist(u) + w
      if w = 0 then push v to the front else push v to the back
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, click cells to toggle walls on and off, and see how many walls
must be broken to reach each cell from the top left.</p>
'''
demo_js = ESC + r'''

const ZB_CODE = ['dist(v) <- infinity; dist(s) <- 0; deque <- [s]', 'while deque not empty {', '  u <- pop front; skip it if already settled, else settle it', '  for each edge (u, v, w) with dist(u) + w < dist(v) {', '    dist(v) <- dist(u) + w; if w = 0: push v to the front', '    else: push v to the back', 'every reachable vertex is settled'];
const ZBR = 4, ZBC = 6;
let zbPlayer = null, zbWall = [];
function zbDrawStep(f) {
    const S = 46, W = ZBC * S + 2, H = ZBR * S + 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a grid maze with distances">';
    for (let i = 0; i < ZBR * ZBC; i++) {
        const x = 1 + (i % ZBC) * S, y = 1 + Math.floor(i / ZBC) * S, cur = i === f.u, nb = i === f.v;
        svg += '<rect x="' + x + '" y="' + y + '" width="' + S + '" height="' + S + '" fill="' + (zbWall[i] ? '#888' : f.done[i] ? '#dde6ff' : 'white') + '" stroke="black" stroke-width="1"/>';
        if (cur || nb) svg += '<rect x="' + (x + 3) + '" y="' + (y + 3) + '" width="' + (S - 6) + '" height="' + (S - 6) + '" fill="none" stroke="' + (cur ? 'red' : 'darkorange') + '" stroke-width="3"/>';
        svg += '<text x="' + (x + S / 2) + '" y="' + (y + S / 2 + 6) + '" text-anchor="middle" font-size="17" fill="' + (zbWall[i] ? 'white' : 'black') + '">' + (f.dist[i] === Infinity ? '' : f.dist[i]) + '</text>';
        svg += '<text x="' + (x + 4) + '" y="' + (y + 12) + '" font-size="10" fill="' + (zbWall[i] ? 'white' : 'gray') + '">' + i + '</text>';
    }
    const dy = ZBR * S + 20;
    svg += '<text x="1" y="' + (dy + 16) + '" font-size="14" fill="gray">deque</text>';
    f.dq.slice(0, 12).forEach((v, k) => svg += '<rect x="' + (52 + k * 30) + '" y="' + dy + '" width="28" height="24" fill="white" stroke="black"/><text x="' + (66 + k * 30) + '" y="' + (dy + 17) + '" text-anchor="middle" font-size="13">' + v + '</text>');
    if (f.dq.length > 12) svg += '<text x="' + (52 + 12 * 30) + '" y="' + (dy + 17) + '" font-size="13">…</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function zbAsk(f, g) {
    if (g.line !== 4 && g.line !== 5) return null;
    return { q: 'The edge from ' + g.u + ' to ' + g.v + ' weighs ' + g.w + '. Where in the deque does ' + g.v + ' go?', a: ['to the front', 'to the back'], right: g.w === 0 ? 0 : 1,
        why: g.w === 0 ? 'It is as close as ' + g.u + ' itself, so nobody in the deque is closer.' : 'It is one step further than ' + g.u + ', so nobody in the deque is further.' };
}

function zbPlay() {
    zbWall = Array.from({ length: ZBR * ZBC }, (_, i) => i > 0 && zWall[Math.floor(i / ZBC) * ZC + (i % ZBC)]);
    const adj = Array.from({ length: ZBR * ZBC }, () => []);
    for (let r = 0; r < ZBR; r++) for (let c = 0; c < ZBC; c++) for (const [dr, dc] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) {
        const rr = r + dr, cc = c + dc; if (rr >= 0 && cc >= 0 && rr < ZBR && cc < ZBC) adj[r * ZBC + c].push([rr * ZBC + cc, zbWall[rr * ZBC + cc] ? 1 : 0]);
    }
    if (!zbPlayer) zbPlayer = new Player(document.getElementById('zbplayer'), { code: ZB_CODE, frames: [], draw: zbDrawStep, ask: zbAsk });
    zbPlayer.load(zeroOneSteps(ZBR * ZBC, adj, 0));
}

const ZR = 12, ZC = 20;
let zWall = Array.from({ length: ZR * ZC }, () => Math.random() < 0.45);
function zRun() {
    zWall[0] = false;
    const adj = Array.from({ length: ZR * ZC }, () => []);
    for (let r = 0; r < ZR; r++) for (let c = 0; c < ZC; c++) for (const [dr, dc] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) {
        const rr = r + dr, cc = c + dc; if (rr >= 0 && cc >= 0 && rr < ZR && cc < ZC) adj[r * ZC + c].push([rr * ZC + cc, zWall[rr * ZC + cc] ? 1 : 0]);
    }
    const st = { settled: 0 }, d = zeroOneBFS(ZR * ZC, adj, 0, st), max = Math.max(...d);
    let html = '<table style="border-collapse: collapse; margin: 1em auto;">';
    for (let r = 0; r < ZR; r++) {
        html += '<tr>';
        for (let c = 0; c < ZC; c++) { const i = r * ZC + c, shade = Math.round(255 - 140 * d[i] / Math.max(1, max));
            html += '<td onclick="zWall[' + i + '] = !zWall[' + i + ']; zRun();" style="width: 1.4em; height: 1.4em; text-align: center; font-size: 0.6em; cursor: pointer; border: 1px solid #999; background: ' + (zWall[i] ? '#555' : 'rgb(' + shade + ',' + shade + ',255)') + '; color: ' + (zWall[i] ? 'white' : 'black') + ';">' + d[i] + '</td>'; }
        html += '</tr>';
    }
    document.getElementById('zout').innerHTML = html + '</table><p>Walls to break to reach the bottom right: <b>' + d[ZR * ZC - 1] + '</b>.</p>';
    zbPlay();
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <p>The player runs the search on the top-left corner of the maze, where entering a wall (grey) costs $1$ and an open cell $0$. Settled cells are blue, the popped vertex is outlined red and the vertex just reached orange.</p>
  <div id="zbplayer"></div>
  <button onClick="zWall = zWall.map(() => Math.random() < 0.45); zRun();">New maze</button>
  <div id="zout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/graph/01_bfs.html">0-1 BFS</a> - cp-algorithms, with the generalisation to small integer weights (Dial\'s algorithm).</li>',
]
page('zero-one-bfs/index.html', '0-1 BFS', body, 'cores/zero-one-bfs.js', demo_js, demo_html, 'zRun();', further)
