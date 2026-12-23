import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You plan a drive from Paris to Rome. Dijkstra's algorithm looks at the
roads towards Brussels as carefully as at those towards Lyon, because it
has no idea where Rome is. A* does, roughly, and that is enough.</p>
<p>A* search finds a shortest path from a
start to a goal by expanding first the places that look closest to the
goal by an estimate, without ever giving up the guarantee of a shortest
path. Dijkstra's algorithm expands places in order of their distance
from the start, in every direction at once; A* adds to that distance an
estimate of what is left, and so heads towards the goal. Hart, Nilsson
and Raphael published it in 1968 for the Shakey robot, and it is how
games route units and route planners search road maps. I'm fond of it
because a single added term, a lower bound on the remaining distance,
changes where the search looks without changing what it finds.</p>

<h3 id="g-plus-h">g Plus h</h3>
<p>For every cell reached, $g$ is the length of the best path found from
the start, and $h$ an estimate of the distance still to go. A* keeps the
reached cells in a priority queue by $f = g + h$ and always expands the
one with the smallest $f$: it moves to its neighbours, improving their
$g$ where it can.</p>
<p>Compare two waiting cells. One is $8$ steps from the start, and at
least $12$ are left to the goal: $f = 20$. The other is $10$ steps away
with at least $5$ left: $f = 15$. Dijkstra's algorithm would take the
first, because it is nearer to the start. A* takes the second, because a
route through it may be much shorter.</p>
<p>Dijkstra's algorithm is the case $h = 0$. On a grid
where each step costs $1$ and moves to one of four neighbours, the
Manhattan distance $|r - r_G| + |c - c_G|$ never overestimates, and on
this grid it saves more than half the work:</p>
<img src="img/compare.svg" alt="the same grid with a wall searched by Dijkstra, which expands 254 cells in every direction, and by A*, which expands 105 cells towards the goal; both paths have 25 steps" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="why-it-stays-exact">Why It Stays Exact</h3>
<p>An estimate is <em>admissible</em> if it never exceeds the true
remaining distance. Then the goal cannot be expanded while a better path
is still waiting: every cell on that better path has $f \le$ its length,
which is less than the $f$ of the goal reached the worse way, so one of
those cells would come out of the queue first. If the estimate is also
<em>consistent</em>, never dropping by more than one step's cost per
step, then $f$ never decreases along a path, and every cell is expanded
once, with its final $g$, as in Dijkstra's algorithm. The Manhattan
distance on a grid is both.</p>
<p>The better the estimate, the fewer cells are expanded: $h = 0$
explores everything closer than the goal, and the exact distance would
expand only cells that lie on shortest paths. Multiplying the estimate by a
weight $w > 1$ gives up exactness for speed, and the path found is at
most $w$ times longer than the shortest. On random grids with $30\%$
walls, Dijkstra's algorithm expanded $2.6$ times as many cells as A* on
average in the demo's tests.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>a_star(start, goal, h) {
  g(start) <- 0; open <- {start}            # a priority queue by f = g + h
  while open is not empty {
    u <- pop the cell with the smallest g(u) + h(u)
    if u = goal then return g(u) and the path by the parent links
    for each neighbour v of u with g(u) + cost(u, v) < g(v) {
      g(v) <- g(u) + cost(u, v); parent(v) <- u
      push v with priority g(v) + h(v)
    }
  }
  return "unreachable"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click cells to add or remove walls, then step through A*. Expanded
cells are blue, cells waiting in the queue outlined, and the cell being
expanded red. The counts compare A* with Dijkstra's algorithm and with
weighted A* on the same grid.</p>
'''
demo_js = ESC + r'''

const AS_CODE = ['g(start) <- 0; open <- {start}', 'pop the open cell u with the smallest f = g + h', '  if u is the goal: follow the parents back', '  for each neighbour: improve g, push with f = g + h', 'the open set is empty: no path'];
const AR = 12, AC = 22, AS_S = [6, 2], AS_G = [5, 19];
let asGrid = [], asPlayer = null;
function asNewGrid(kind) {
    asGrid = Array.from({ length: AR }, () => new Array(AC).fill(0));
    if (kind === 'wall') { for (let r = 1; r < AR - 1; r++) asGrid[r][12] = 1; for (let c = 7; c <= 12; c++) asGrid[1][c] = 1; }
    else for (let r = 0; r < AR; r++) for (let c = 0; c < AC; c++) asGrid[r][c] = Math.random() < 0.28 ? 1 : 0;
    asGrid[AS_S[0]][AS_S[1]] = 0; asGrid[AS_G[0]][AS_G[1]] = 0;
    asRun();
}
function asDraw(f) {
    const CS = 26, closed = f.closed, open = new Set(f.open), path = new Set((f.path || []).map(([r, c]) => r * AC + c));
    let svg = '<svg id="assvg" viewBox="0 0 ' + (AC * CS + 2) + ' ' + (AR * CS + 2) + '" width="' + (AC * CS + 2) + '" style="max-width: 100%; cursor: pointer;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the grid, the expanded cells and the path">';
    for (let r = 0; r < AR; r++) for (let c = 0; c < AC; c++) {
        const i = r * AC + c, x = 1 + c * CS, y = 1 + r * CS, wall = asGrid[r][c];
        const fill = wall ? '#555' : path.has(i) ? 'red' : i === f.cur ? '#ffe2d9' : closed[i] ? '#dde6ff' : 'white';
        svg += '<rect data-i="' + i + '" x="' + x + '" y="' + y + '" width="' + CS + '" height="' + CS + '" fill="' + fill + '" stroke="' + (i === f.cur ? 'red' : open.has(i) ? 'blue' : '#cccccc') + '" stroke-width="' + (i === f.cur || open.has(i) ? 2 : 1) + '"/>';
        if (i === AS_S[0] * AC + AS_S[1] || i === AS_G[0] * AC + AS_G[1]) svg += '<text x="' + (x + CS / 2) + '" y="' + (y + CS / 2 + 5) + '" text-anchor="middle" font-size="14" fill="' + (path.has(i) ? 'white' : 'black') + '" pointer-events="none">' + (i === AS_G[0] * AC + AS_G[1] ? 'G' : 'S') + '</text>';
    }
    return svg + '</svg>';
}
function asRun() {
    if (!asPlayer) {
        asPlayer = new Player(document.getElementById('asplayer'), { code: AS_CODE, frames: [], draw: asDraw });
        asPlayer.view.addEventListener('click', ev => {
            const cell = ev.target.closest('[data-i]'); if (!cell) return;
            const i = Number(cell.getAttribute('data-i')), r = Math.floor(i / AC), c = i % AC;
            if ((r === AS_S[0] && c === AS_S[1]) || (r === AS_G[0] && c === AS_G[1])) return;
            asGrid[r][c] ^= 1; asRun();
        });
    }
    asPlayer.load(aStarSteps(asGrid, AS_S, AS_G));
    asPlayer.go(1e9);
    const a = aStar(asGrid, AS_S, AS_G), d = dijkstraGrid(asGrid, AS_S, AS_G), w = aStar(asGrid, AS_S, AS_G, manhattan, 2);
    document.getElementById('asnote').textContent = a.path ? 'Shortest path ' + a.dist + ' steps. A* expanded ' + a.expanded + ' cells, Dijkstra ' + d.expanded + '; weighted A* (w = 2) expanded ' + w.expanded + ' and found a path of ' + w.dist + ' steps.' : 'The goal cannot be reached.';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="asNewGrid('wall')">A wall</button>
  <button onClick="asNewGrid('random')">Random walls</button>
  <div id="asplayer"></div>
  <p id="asnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TSSC.1968.300136">A Formal Basis for the Heuristic Determination of Minimum Cost Paths</a> - Hart, Nilsson and Raphael (1968), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01386390">A Note on Two Problems in Connexion with Graphs</a> - Dijkstra (1959), the case h = 0.</li>',
 '<li><a rel="external" href="https://www.redblobgames.com/pathfinding/a-star/introduction.html">Introduction to the A* Algorithm</a> - Amit Patel, Red Blob Games, with interactive diagrams for games.</li>',
 '<li><a href="../zero-one-bfs/index.html">0-1 BFS</a> - another shortest-path search that orders its frontier cleverly.</li>',
]
page('a-star/index.html', 'A* Search', body, 'cores/a-star.js', demo_js, demo_html, "asNewGrid('wall');", further)
