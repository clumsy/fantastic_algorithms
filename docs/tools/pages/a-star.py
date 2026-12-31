import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to drive from Paris to Rome. Would you look at the road to Brussels first? It is the nearest city on the map. But Brussels is in the north, and Rome is in the south. You see at a glance that this makes no sense.</p>
<p>A computer doesn't see that. The famous <a href="../dijkstra/index.html">net of fuses</a> burns in all directions equally fast, towards Brussels just as towards Lyon. It finds the shortest way for sure. But it looks at half of Europe for it.</p>
<p>All it needs is a little hint. How far is it from here to Rome <em>at least</em>, as the crow flies? With this hint it heads for the goal, and the way it finds is still the shortest.</p>
<p>That is how characters in games find their way, and how a satnav plans a route.</p>
<p>I like it because one small addition makes blind searching into looking.</p>

<h3 id="g-plus-h">To Rome</h3>
<p>For each city there are two numbers. The first is how far you have driven to get there. The second is how far it still is to Rome at least, in a straight line. Together they say how long the whole trip is at best if you go through this city. Here are the three cities next to Paris, roughly in kilometres:</p>
<table class="steps">
<thead><tr><th>city</th><th>driven</th><th>at least left</th><th>together</th></tr></thead>
<tbody>
<tr><td>Brussels</td><td>315</td><td>1173</td><td>1488</td></tr>
<tr><td>Lyon</td><td>465</td><td>749</td><td class="result">1214</td></tr>
<tr><td>Strasbourg</td><td>490</td><td>829</td><td>1319</td></tr>
</tbody>
</table>
<p>Brussels is nearest, but Lyon is the most promising. <b>So always go on where the sum is smallest.</b> From Lyon you get to Turin, from Strasbourg to Milan, and from both to Rome. This is the order in which the cities are looked at:</p>
<table class="steps">
<thead><tr><th>city</th><th>driven</th><th>at least left</th><th>together</th></tr></thead>
<tbody>
<tr><td>Paris</td><td>0</td><td>1105</td><td>1105</td></tr>
<tr><td>Lyon</td><td>465</td><td>749</td><td>1214</td></tr>
<tr><td>Turin</td><td>780</td><td>524</td><td>1304</td></tr>
<tr><td>Strasbourg</td><td>490</td><td>829</td><td>1319</td></tr>
<tr><td>Milan</td><td>980</td><td>477</td><td>1457</td></tr>
<tr><td>Rome</td><td>1470</td><td>0</td><td class="result">1470</td></tr>
</tbody>
</table>
<p>Rome is reached, with $1470$ kilometres through Lyon and Turin. Brussels is still waiting, with $1488$. Nobody has ever looked at the roads there. And nobody has to. Through Brussels it is at least $1488$, and that is already too much.</p>

<h3 id="why-it-stays-exact">Why It Can't Go Wrong</h3>
<p>The hint only has to keep one promise. <b>It must never be too large.</b> The straight line keeps it, because no road is shorter than that.</p>
<p>Suppose there were a shorter way to Rome than the one found. Then one of its cities would still be waiting. Its sum would be at most the length of that shorter way, so smaller than $1470$. It would have had its turn before Rome. So there is no such way.</p>
<p>If the hint is too large somewhere, this is no longer true. Then the best way can look worse than it is, and you never come back to it.</p>

<h3 id="how-much">How Much Does It Save?</h3>
<p>Here is a room with a wall in the middle. Each step goes to one of the four squares next to it. The hint is easy here, so many columns plus so many rows. The blue squares were looked at:</p>
<img src="img/compare.svg" alt="the same room with a wall twice; above, without a hint, 254 squares are blue, in every direction around the start; below, with a hint, only 105, most of them towards the goal; both ways have 25 steps"/>
<p>Both find a way of $25$ steps. Without a hint $254$ squares had to be looked at, with it $105$. In rooms with many small walls it was $2.6$ times fewer on average.</p>
<p>The better the hint, the more you save. If it is always $0$, you have the net of fuses again. If it were exactly right, you would go straight along the shortest way.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about the goal:</p>
<ul>
<li><b>One start, one goal, and you can guess how far it still is.</b> Take this.</li>
<li><b>The ways to all places at once,</b> or no idea where the goal is. Take <a href="../dijkstra/index.html">the net of fuses</a>.</li>
<li><b>Every step costs the same, and the map is small.</b> Then <a href="../bfs-dfs/index.html">ring by ring</a> is simpler.</li>
<li><b>A puzzle with an enormous number of positions.</b> Then the waiting list gets too long. See <a href="../fifteen-puzzle/index.html">the sliding puzzle</a>.</li>
<li><b>Good is good enough, but it has to be quick.</b> Take the hint twice. Then the way is at most twice as long as the shortest, and usually hardly longer at all.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Slanting steps.</b> If they are allowed, columns plus rows is too much. A slanting step does both at once. Take the larger of the two numbers.</p>
<p><b>Kilometres or minutes?</b> If you want the quickest way, the hint has to be in minutes too. Divide the straight line by the highest speed there is anywhere.</p>
<p><b>Stop only when the goal has its turn.</b> When you see Rome for the first time, it is only put on the list. A shorter way may still come.</p>
<p><b>Many equal sums.</b> On an open field that happens all the time. Then take the one that is nearer to the goal first. That saves a lot.</p>
<p>Peter Hart, Nils Nilsson and Bertram Raphael published it in 1968, for a robot called Shakey that found its way through rooms. A hint that is never too large is called admissible in books.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>way(start, goal) {
  driven[start] <- 0
  waiting <- start
  while somebody is waiting {
    u <- the one with the smallest
         driven[u] + at_least(u, goal)
    if u = goal {
      follow came_from back to the start
      return the way
    }
    for each neighbour v of u {
      d <- driven[u] + length(u, v)
      if d &lt; driven[v] {
        driven[v] <- d
        came_from[v] <- u
        put v on the waiting list
      }
    }
  }
  return "there is no way"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click on squares to build walls or take them away. Then go through it step by step. Blue squares have had their turn, and those with a blue edge are waiting. Below you see how many squares were looked at with the hint, without it, and with the hint counted twice.</p>
'''
demo_js = ESC + r'''

const AS_CODE = ['only the start is waiting', 'take the one with the smallest sum', '  is it the goal? then go back the way you came', '  put its neighbours on the waiting list', 'nobody is waiting: there is no way'];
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
    let svg = '<svg id="assvg" viewBox="0 0 ' + (AC * CS + 2) + ' ' + (AR * CS + 2) + '" width="' + (AC * CS + 2) + '" style="max-width: 100%; cursor: pointer;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a room with walls, the squares that were looked at, and the way">';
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
    document.getElementById('asnote').textContent = a.path ? 'The shortest way has ' + a.dist + ' steps. With the hint ' + a.expanded + ' squares were looked at, without it ' + d.expanded + '. With the hint counted twice it was ' + w.expanded + ', and the way had ' + w.dist + ' steps.' : 'There is no way to the goal.';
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
