import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are in a maze and have a sledgehammer. Walking costs you nothing, you have all the time in the world. But breaking through a wall is hard work. <b>What is the fewest number of walls until you are out?</b></p>
<p>The shortest way isn't what you want. It may lead through two walls, while a detour needs only one. So don't count the steps, count the swings.</p>
<p>That happens more often than you think. On the underground you want to change as seldom as possible, and it doesn't matter how many stations you ride. In a town with one-way streets somebody asks how many signs you would have to turn round, so that you get from here to there.</p>
<p>I like it because you hardly need to change anything in the usual method. You only let some of them jump the queue.</p>

<h3 id="the-deque">A Small Maze</h3>
<p>You begin at a and want to get to o. The dark ones are walls. In each cell stands how many walls you need to get there:</p>
<img src="img/maze.svg" alt="a maze of three rows with five cells each, named a to o; c, f, h, j and n are walls; an orange way goes from a over b, g, l and m through the wall n to o, and in o stands 1"/>
<p>Make a row of all the cells you know but haven't visited yet. In front stand those with the fewest walls. Always take the first one, and look where you can go from there:</p>
<ul>
<li><b>If the way is free,</b> the next cell needs no more walls than this one. So it goes <b>to the front</b>.</li>
<li><b>If there is a wall,</b> it needs one more. So it goes <b>to the back</b>.</li>
</ul>
<p>Behind each letter stands how many walls it needs:</p>
<table class="steps words">
<thead><tr><th>take</th><th>free, to the front</th><th>wall, to the back</th><th>the row now</th></tr></thead>
<tbody>
<tr><td>a 0</td><td>b</td><td>f</td><td>b 0, f 1</td></tr>
<tr><td>b 0</td><td>g</td><td>c</td><td>g 0, f 1, c 1</td></tr>
<tr><td>g 0</td><td>l</td><td>h</td><td>l 0, f 1, c 1, h 1</td></tr>
<tr><td>l 0</td><td>k, m</td><td></td><td>k 0, m 0, f 1, c 1, h 1</td></tr>
<tr><td>k 0</td><td></td><td></td><td>m 0, f 1, c 1, h 1</td></tr>
<tr><td>m 0</td><td></td><td>n</td><td>f 1, c 1, h 1, n 1</td></tr>
</tbody>
</table>
<p>Now everything that you can reach without a single swing is done. Only then come those with one wall. When it is the turn of n, the way to o is free, and so <b>o has 1</b>. Along the top it would have been two.</p>

<h3 id="why-it-works">Why Is the First One Always Right?</h3>
<p>Look at the row at any moment. In it there are never more than <b>two different numbers</b>, and they are in order: first the smaller ones, then those with one more.</p>
<p>It stays like that. Say you take one with 3. What is free has 3 as well and belongs in front. What lies behind a wall has 4 and belongs at the back, and nobody there has more than 4. So the row is sorted without anybody ever sorting it.</p>
<p>And since the first one has the smallest number, you can't find a better way to it later. All the others in the row have at least as many walls already.</p>

<h3 id="how-much">What Does It Save?</h3>
<p>You could also use the general method for roads of any length. But it has to look for the right place for each new cell. With a million cells that takes up to twenty steps. Here it is always one, at the front or at the back.</p>
<p>I tried it on a maze with a thousand times a thousand cells, half of them walls at random. To get from one corner to the opposite one you have to break 129 walls. The straight way would have been about 1,000.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at what the steps cost:</p>
<ul>
<li><b>Each step costs the same.</b> Then an ordinary queue is enough, and you search <a href="../bfs-dfs/index.html">in rings around the start</a>.</li>
<li><b>Nothing or one.</b> Take this. It also works for nothing or five, as long as there are only these two.</li>
<li><b>All kinds of costs.</b> Then take <a href="../dijkstra/index.html">Dijkstra's method</a>.</li>
<li><b>You know in which direction the exit lies.</b> Then <a href="../a-star/index.html">A*</a> saves a lot of looking.</li>
<li><b>Some steps even give you something back.</b> Then only <a href="../bellman-ford/index.html">Bellman-Ford</a> helps.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Settle a cell only when you take it out,</b> not when you put it in. In the row it may first stand at the back, and later somebody finds a free way to it.</p>
<p><b>So a cell may stand in the row twice.</b> When it comes up the second time, just skip it.</p>
<p><b>Only 0 and 1.</b> If a wall costs 2 and another 1, the row isn't sorted any more, and the answers are wrong.</p>
<p><b>Does the wall count on the way in or on the way out?</b> Decide on one, otherwise you count each wall twice.</p>
<p>It is called 0-1 BFS, because the steps cost 0 or 1. A row that is open at both ends is called a deque.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fewest_walls(start) {
  walls[each cell] <- infinity
  walls[start] <- 0
  row <- [start]
  while row isn't empty {
    here <- take the first of row
    if here is done: skip it
    here is done
    for each neighbour next {
      w <- walls[here] + (1 if next is a wall, else 0)
      if w &lt; walls[next] {
        walls[next] <- w
        if next is free: next goes to the front of row
        else: next goes to the back of row
      }
    }
  }
  return walls
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here you can go through the small maze step by step. Below it lies the row. Can you say each time whether the next one goes to the front or to the back? The big maze underneath begins with the same corner. Click on a cell to build a wall or tear it down.</p>
'''
demo_js = ESC + r'''

const ZB_CODE = ['only the start is in the row, with 0 walls', 'as long as somebody is in the row', '  take the first one, it is done now', '  for each neighbour that gets a better number', '    the way is free: to the front', '    there is a wall: to the back', 'the row is empty, and all numbers are right'];
const ZBR = 3, ZBC = 5;
let zbPlayer = null, zbWall = [];
const zbName = v => 'abcdefghijklmno'[v], zbWalls = n => n === 0 ? 'no wall' : n === 1 ? 'one wall' : n + ' walls';
function zbNote(f) {
    if (f.line === 0) return 'You stand at a. Nobody else is in the row yet.';
    if (f.line === 6) return 'The row is empty. To get to o you need ' + zbWalls(f.dist[ZBR * ZBC - 1]) + '.';
    if (f.v < 0) return /already/.test(f.note) ? zbName(f.u) + ' comes up a second time. It is done already, so skip it.' : 'Take ' + zbName(f.u) + ' from the front. To get there you need ' + zbWalls(f.dist[f.u]) + '.';
    return f.w ? 'Between ' + zbName(f.u) + ' and ' + zbName(f.v) + ' you have to break a wall. So ' + zbName(f.v) + ' has ' + f.dist[f.v] + ' and goes to the back.' : 'From ' + zbName(f.u) + ' to ' + zbName(f.v) + ' the way is free. So ' + zbName(f.v) + ' has ' + f.dist[f.v] + ' and goes to the front.';
}
function zbDrawStep(f) {
    const S = 46, W = ZBC * S + 2, H = ZBR * S + 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a small maze, and in each cell the number of walls to get there">';
    for (let i = 0; i < ZBR * ZBC; i++) {
        const x = 1 + (i % ZBC) * S, y = 1 + Math.floor(i / ZBC) * S, cur = i === f.u, nb = i === f.v;
        svg += '<rect x="' + x + '" y="' + y + '" width="' + S + '" height="' + S + '" fill="' + (zbWall[i] ? '#888' : f.done[i] ? '#dde6ff' : 'white') + '" stroke="black" stroke-width="1"/>';
        if (cur || nb) svg += '<rect x="' + (x + 3) + '" y="' + (y + 3) + '" width="' + (S - 6) + '" height="' + (S - 6) + '" fill="none" stroke="' + (cur ? 'blue' : 'darkorange') + '" stroke-width="3"/>';
        svg += '<text x="' + (x + S / 2) + '" y="' + (y + S / 2 + 6) + '" text-anchor="middle" font-size="17" fill="' + (zbWall[i] ? 'white' : 'black') + '">' + (f.dist[i] === Infinity ? '' : f.dist[i]) + '</text>';
        svg += '<text x="' + (x + 4) + '" y="' + (y + 12) + '" font-size="13" fill="' + (zbWall[i] ? 'white' : 'gray') + '">' + zbName(i) + '</text>';
    }
    const dy = ZBR * S + 20;
    svg += '<text x="1" y="' + (dy + 16) + '" font-size="14" fill="gray">row</text>';
    f.dq.slice(0, 12).forEach((v, k) => svg += '<rect x="' + (52 + k * 30) + '" y="' + dy + '" width="28" height="24" fill="white" stroke="black"/><text x="' + (66 + k * 30) + '" y="' + (dy + 17) + '" text-anchor="middle" font-size="13">' + zbName(v) + ' ' + f.dist[v] + '</text>');
    if (f.dq.length > 12) svg += '<text x="' + (52 + 12 * 30) + '" y="' + (dy + 17) + '" font-size="13">…</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function zbAsk(f, g) {
    if (g.line !== 4 && g.line !== 5) return null;
    return { q: (g.w ? 'Between ' + zbName(g.u) + ' and ' + zbName(g.v) + ' there is a wall' : 'From ' + zbName(g.u) + ' to ' + zbName(g.v) + ' the way is free') + '. Where in the row does ' + zbName(g.v) + ' go?', a: ['to the front', 'to the back'], right: g.w === 0 ? 0 : 1,
        why: g.w === 0 ? 'It needs no more walls than ' + zbName(g.u) + ', so nobody in the row needs fewer.' : 'It needs one wall more than ' + zbName(g.u) + ', and nobody in the row needs more than that.' };
}

function zbPlay() {
    zbWall = Array.from({ length: ZBR * ZBC }, (_, i) => i > 0 && zWall[Math.floor(i / ZBC) * ZC + (i % ZBC)]);
    const adj = Array.from({ length: ZBR * ZBC }, () => []);
    for (let r = 0; r < ZBR; r++) for (let c = 0; c < ZBC; c++) for (const [dr, dc] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) {
        const rr = r + dr, cc = c + dc; if (rr >= 0 && cc >= 0 && rr < ZBR && cc < ZBC) adj[r * ZBC + c].push([rr * ZBC + cc, zbWall[rr * ZBC + cc] ? 1 : 0]);
    }
    if (!zbPlayer) zbPlayer = new Player(document.getElementById('zbplayer'), { code: ZB_CODE, frames: [], draw: zbDrawStep, ask: zbAsk });
    zbPlayer.load(zeroOneSteps(ZBR * ZBC, adj, 0).map(f => ({ ...f, note: zbNote(f) })));
}

const ZR = 12, ZC = 20;
let zWall = Array.from({ length: ZR * ZC }, () => Math.random() < 0.45);
['..#..', '#.#.#', '...#.'].forEach((l, r) => [...l].forEach((ch, c) => zWall[r * ZC + c] = ch === '#'));     // the corner is the maze of the text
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
    document.getElementById('zout').innerHTML = html + '</table><p>To get to the bottom right you have to break <b>' + zbWalls(d[ZR * ZC - 1]) + '</b>.</p>';
    zbPlay();
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <p>Walls are grey, and cells that are done are light blue. The one just taken has a blue frame and the neighbour an orange one.</p>
  <div id="zbplayer"></div>
  <button onClick="zWall = zWall.map(() => Math.random() < 0.45); zRun();">Another maze</button>
  <div id="zout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/graph/01_bfs.html">0-1 BFS</a> - cp-algorithms, with the generalisation to small integer weights (Dial\'s algorithm).</li>',
]
page('zero-one-bfs/index.html', '0-1 BFS', body, 'cores/zero-one-bfs.js', demo_js, demo_html, 'zRun();', further)
