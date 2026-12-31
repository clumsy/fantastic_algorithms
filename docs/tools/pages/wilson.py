import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to print a book of mazes. Each should have exactly one way between any two rooms, and no room may be walled off. A computer is to make them up. But how, so that every possible maze has the same chance?</p>
<p>That is harder than it sounds. The obvious ways all have their favourites. Some of them never draw certain mazes at all. After a few pages the reader notices that all mazes look alike.</p>
<p>You can't write down all mazes and draw lots either. With $14$ times $14$ rooms there are about $10^{88}$ of them, more than there are atoms in the universe.</p>
<p>But you can walk around in the rooms like a drunkard and forget all your detours. In the end you have a maze, and it is perfectly fair.</p>
<p>I like it because forgetting is usually a bad thing, and here it is exactly what makes it fair.</p>

<h3 id="loop-erased-walks">Nine Rooms</h3>
<p>Take nine rooms, numbered like the keys of a phone. At first all doors are closed. The maze consists of room $5$ only:</p>
<table class="steps">
<tbody>
<tr><td>1</td><td>2</td><td>3</td></tr>
<tr><td>4</td><td class="result">5</td><td>6</td></tr>
<tr><td>7</td><td>8</td><td>9</td></tr>
</tbody>
</table>
<p>Now stand in room $1$ and wander about. In each room a die tells you where to go next. Whenever you leave a room, you draw an arrow on the floor in the direction you go. If there is one already, you wipe it out first. You stop as soon as you come to the maze.</p>
<p>Say you go $1, 2, 3, 2, 5$. In room $2$ you first drew an arrow to $3$. The second time you wiped it out and drew one to $5$. Now follow the arrows from room $1$. They lead to $2$ and straight on to $5$. <b>The detour to room $3$ is forgotten.</b> Open the doors along this way, and the rooms $1$ and $2$ belong to the maze.</p>
<p>Then go on from any room that doesn't belong to it yet:</p>
<table class="steps words">
<thead><tr><th>start</th><th>the walk</th><th>what the arrows say</th></tr></thead>
<tbody>
<tr><td>1</td><td>1, 2, 3, 2, 5</td><td class="result">1, 2, 5</td></tr>
<tr><td>3</td><td>3, 6, 9, 6, 5</td><td class="result">3, 6, 5</td></tr>
<tr><td>4</td><td>4, 7, 8, 5</td><td class="result">4, 7, 8, 5</td></tr>
<tr><td>9</td><td>9, 8</td><td class="result">9, 8</td></tr>
</tbody>
</table>
<p>After four walks all rooms are in. On the left you see the first walk, on the right the finished maze:</p>
<img src="img/walk.svg" alt="left the nine rooms with the first walk dashed, from 1 to 2, to 3, back to 2 and down to 5, and what is left of it in blue, 1 to 2 to 5; right the finished maze with walls, and the way through the rooms as thin blue lines"/>
<p>There is exactly one way between any two rooms. A walk stops as soon as it reaches the maze, so no circle can ever close.</p>

<h3 id="why-every-tree-is-equally-likely">Is It Really Fair?</h3>
<p>I tried it with six rooms, two rows of three. There are only $15$ mazes for them. I drew $150{,}000$, so each should come about $10{,}000$ times:</p>
<table class="steps words">
<thead><tr><th>how it is drawn</th><th>the rarest maze</th><th>the most frequent</th></tr></thead>
<tbody>
<tr><td>go on until you are stuck, then back</td><td>never</td><td>14,722</td></tr>
<tr><td>open doors in random order</td><td>8,816</td><td>10,847</td></tr>
<tr><td>wander and forget</td><td class="result">9,833</td><td class="result">10,188</td></tr>
</tbody>
</table>
<p>The first way never draws one of the $15$ at all. The last one differs only as much as chance allows.</p>
<p>Why is that so? Imagine that a shuffled pile of cards has always been lying in every room. On each card stands a neighbouring room. Whoever comes in takes the top card and goes there. So the whole walk is settled beforehand by the piles.</p>
<p>If you go in a circle, the cards of this circle are gone. And here comes the surprise. It makes no difference in which order you take the circles away. The same cards always disappear, and in the end the same maze lies on top. What lies on top was shuffled as well as all the rest. So no maze is preferred.</p>

<h3 id="how-long">How Long Does It Take?</h3>
<p>The first walk takes longest, because it has to find a single room. After that the maze grows, and you bump into it sooner and sooner. For a maze of $60$ times $40$ rooms my computer needed a few thousandths of a second. Here is one with $14$ times $14$:</p>
<img src="img/maze.svg" alt="a maze with 14 by 14 rooms, drawn by random walks with their detours forgotten"/>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how fair it has to be:</p>
<ul>
<li><b>Every maze must have the same chance.</b> Take this. In science that matters, for example when somebody asks how often a network stays connected.</li>
<li><b>It should only look nice.</b> Then <a href="../bfs-dfs/index.html">go on until you are stuck</a>. That gives long winding ways, and players like those.</li>
<li><b>Many short dead ends.</b> Open doors in random order if they don't close a circle. <a href="../union-find/index.html">Islands with signposts</a> tell you whether they do.</li>
<li><b>You only want to know how many mazes there are.</b> That can be <a href="../matrix-tree/index.html">calculated</a> without drawing a single one.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Always draw the arrow anew.</b> Only the last arrow in a room counts. If you keep the first one, you follow the detours and may go round in a circle for ever.</p>
<p><b>The die has to be fair in each room.</b> In a corner there are two neighbours, in the middle four. Each must have the same chance.</p>
<p><b>Rooms that can't be reached.</b> If a room has no way to the maze, you walk for ever. So check beforehand that everything is connected.</p>
<p><b>Begin in the middle.</b> The result is fair from any room. But from the middle the first walk is shorter.</p>
<p>David Wilson published it in 1996. In books a maze like this is a uniform spanning tree, and the walk without its detours is a loop-erased random walk.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fair_maze(rooms) {
  the maze is one room, any you like
  for each room s that isn't in the maze yet {
    u <- s
    while u isn't in the maze {     # wander about
      arrow[u] <- a random neighbour of u
      u <- arrow[u]
    }
    u <- s
    while u isn't in the maze {    # follow the arrows
      open the door from u to arrow[u]
      u now belongs to the maze
      u <- arrow[u]
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>With each step one more walk joins the maze, in blue, without its detours. The black dot is the room where it all began. At the end you see it with walls. How does the length of the walks change?</p>
'''
demo_js = ESC + r'''

const WI_CODE = ['the maze is a single room', 'from a room outside, wander until you come to the maze', 'follow the last arrows, and open the doors on the way', 'every room is in the maze'];
let wiPlayer = null, wiW = 20, wiH = 12;
function wiDraw(f) {
    const C = Math.floor(440 / wiW), X = v => 15 + (v % wiW) * C + C / 2, Y = v => 15 + Math.floor(v / wiW) * C + C / 2;
    let svg = '<svg viewBox="0 0 ' + (wiW * C + 30) + ' ' + (wiH * C + 30) + '" width="' + (wiW * C + 30) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the maze so far">';
    if (f.maze) {
        svg += '<rect x="15" y="15" width="' + wiW * C + '" height="' + wiH * C + '" fill="none" stroke="black" stroke-width="2"/>';
        for (let v = 0; v < wiW * wiH; v++) {
            const x = v % wiW, y = Math.floor(v / wiW);
            if (x + 1 < wiW && f.parent[v] !== v + 1 && f.parent[v + 1] !== v) svg += '<line x1="' + (15 + (x + 1) * C) + '" y1="' + (15 + y * C) + '" x2="' + (15 + (x + 1) * C) + '" y2="' + (15 + (y + 1) * C) + '" stroke="black" stroke-width="1.5"/>';
            if (y + 1 < wiH && f.parent[v] !== v + wiW && f.parent[v + wiW] !== v) svg += '<line x1="' + (15 + x * C) + '" y1="' + (15 + (y + 1) * C) + '" x2="' + (15 + (x + 1) * C) + '" y2="' + (15 + (y + 1) * C) + '" stroke="black" stroke-width="1.5"/>';
        }
        return svg + '</svg>';
    }
    for (let v = 0; v < wiW * wiH; v++) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="1.5" fill="#999999"/>';
    f.edges.forEach(([a, b]) => svg += '<line x1="' + X(a) + '" y1="' + Y(a) + '" x2="' + X(b) + '" y2="' + Y(b) + '" stroke="black" stroke-width="2.5"/>');
    if (f.path) svg += '<polyline points="' + f.path.map(v => X(v) + ',' + Y(v)).join(' ') + '" fill="none" stroke="blue" stroke-width="3"/><circle cx="' + X(f.path[0]) + '" cy="' + Y(f.path[0]) + '" r="4" fill="white" stroke="blue" stroke-width="2"/>';
    svg += '<circle cx="' + X(f.root) + '" cy="' + Y(f.root) + '" r="4.5" fill="black"/>';
    return svg + '</svg>';
}
function wiRun() {
    [wiW, wiH] = document.getElementById('wis').value.split('x').map(Number);
    const adj = gridGraph(wiW, wiH), root = Math.floor(wiH / 2) * wiW + Math.floor(wiW / 2), edges = [], frames = [];
    let lastSteps = 0, count = 0;
    frames.push({ line: 0, edges: [], path: null, root, note: 'The maze is a single room.' });
    const res = wilson(adj, root, Math.random, path => {
        count++;
        frames.push({ line: 2, edges: edges.slice(), path, root, note: 'Walk ' + count + ' brings ' + (path.length - 1) + (path.length === 2 ? ' room' : ' rooms') + '. Now ' + (edges.length + path.length) + ' of ' + wiW * wiH + ' are in the maze.' });
        for (let k = 0; k + 1 < path.length; k++) edges.push([path[k], path[k + 1]]);
    });
    frames.push({ line: 3, edges, path: null, root, note: 'Done after ' + count + ' walks with ' + res.steps + ' steps. ' + edges.length + ' doors are open, so ' + (res.steps - edges.length) + ' steps were forgotten.' });
    frames.push({ line: 3, maze: true, parent: res.parent, edges, root, note: 'The same maze with its walls.' });
    if (!wiPlayer) wiPlayer = new Player(document.getElementById('wiplayer'), { code: WI_CODE, frames: [], draw: wiDraw });
    wiPlayer.load(frames);
    wiPlayer.go(1e9);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>rooms <select id="wis" onchange="wiRun()"><option value="8x6">8 x 6</option><option value="20x12" selected>20 x 12</option><option value="40x24">40 x 24</option></select></label>
  <button onClick="wiRun()">New maze</button>
  <div id="wiplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/237814.237880">Generating Random Spanning Trees More Quickly than the Cover Time</a> - Wilson (1996).</li>',
 '<li><a href="../union-find/index.html">Union-Find</a> - what a randomised Kruskal maze, the biased alternative, is built with.</li>',
]
page('wilson/index.html', "Wilson's Algorithm", body, 'cores/wilson.js', demo_js, demo_html, 'wiRun();', further)
