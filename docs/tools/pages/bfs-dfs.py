import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for the exit of a maze. With a crowd of helpers you would
send one down every passage at once, and the first to get out has found the
shortest way. Alone you would follow one passage to its end, come back, and
try the next, marking the walls with chalk. These are the two ways to search
anything.</p>
<p>The first is called breadth-first search, or BFS, and the second depth-first search, or DFS. A maze is only one use for them. Friends of
friends, the moves of a puzzle, the files in a folder and the programs that must be installed before another one are all searched like
this.</p>
<p>Charles Trémaux walked mazes with chalk in the 19th century. Edward Moore published the search with helpers in 1959.</p>
<p>I like how small the difference is. You keep a list of what to look at next, and take either the oldest or the newest.</p>

<h3 id="breadth-first-search">With Helpers: Breadth First</h3>
<p>Here is a maze with nine rooms. You are in $s$, and the exit is in $h$. You don't really need helpers. Keep a list of the rooms where
somebody would be waiting, and always go to the one that has waited longest. Each time put the rooms next door at the end of the list, unless
you have seen them before:</p>
<table class="steps">
<thead><tr><th>go to</th><th>new</th><th>waiting</th></tr></thead>
<tbody>
<tr><td>s</td><td>a, b</td><td>a, b</td></tr>
<tr><td>a</td><td>c</td><td>b, c</td></tr>
<tr><td>b</td><td>d</td><td>c, d</td></tr>
<tr><td>c</td><td>e</td><td>d, e</td></tr>
<tr><td>d</td><td>f</td><td>e, f</td></tr>
<tr><td>e</td><td>g</td><td>f, g</td></tr>
<tr><td>f</td><td></td><td>g</td></tr>
<tr><td>g</td><td class="result">h</td><td class="result">h</td></tr>
</tbody>
</table>
<p>First come the rooms next to $s$, then those two corridors away, then three. The numbers say how many corridors it is:</p>
<img src="img/bfs.svg" alt="a maze of 9 rooms in columns by their distance from s: s at 0; a and b at 1; c and d at 2; e and f at 3; g at 4; h at 5. The corridors by which a room was found first are solid, the others dashed and gray" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>So the first way that you find is the shortest.</b> Remember for each room from where you saw it first, and go back from the end: $h$, $g$,
$e$, $c$, $a$, $s$. That is five corridors, and there is no shorter way.</p>

<h3 id="depth-first-search">Alone with Chalk: Depth First</h3>
<p>Now you are alone. From every room take the first corridor that leads to a room without a chalk mark. If there is none, go back one room:</p>
<img src="img/alone.svg" alt="the same maze searched alone: s, a, c, b, d, e, g and f are entered one after the other, numbered 1 to 8; f is a dead end, so you go back to g and find h, number 9; the way walked is s, a, c, b, d, e, g, h with seven corridors" style="display: block; width: 90%; margin: 2em auto;"/>
<p>You go $s, a, c, b, d, e, g$ and into $f$. All the rooms around $f$ have a mark, so go back to $g$. From there you find $h$.</p>
<p><b>It isn't the shortest way.</b> You have come through seven corridors and not five. But you only had to remember the way behind you, and you
never had to jump from one end of the maze to the other.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Both get to every room. It depends on what you want to know:</p>
<ul>
<li><b>You want the fewest steps:</b> breadth first. How many handshakes is it to somebody, and how few moves solve the puzzle?
<a href="../dinic/index.html">Dinic's Maximum Flow</a> and <a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> use it to go
only along shortest paths. If the corridors have different lengths, take <a href="../dijkstra/index.html">Dijkstra's Algorithm</a>.</li>
<li><b>You want to know what comes before what,</b> or whether something runs in a circle: depth first. The next section shows how.
<a href="../tarjan-scc/index.html">Tarjan's Strongly Connected Components</a> and
<a href="../lowest-common-ancestor/index.html">Lowest Common Ancestor</a> build on it.</li>
<li><b>You only want to know what you can reach:</b> either one. Start in a room that has no mark yet, mark all that you can reach, and
count how often you have to start. Then you know how many separate parts there are. <a href="../flood-fill/index.html">Flood Fill</a> colours an
area like this.</li>
</ul>

<h3 id="getting-dressed">Getting Dressed</h3>
<p>Trousers come before shoes and before the belt. Socks come before shoes. In which order do you put them on?</p>
<p>Search depth first. An arrow goes from each thing to those that come after it. Whenever you can't get any further from a thing, write it
down:</p>
<table class="steps">
<thead><tr><th>go to</th><th>from there to</th><th>write down</th></tr></thead>
<tbody>
<tr><td>trousers</td><td>shoes</td><td></td></tr>
<tr><td>shoes</td><td></td><td>shoes</td></tr>
<tr><td>trousers</td><td>belt</td><td></td></tr>
<tr><td>belt</td><td></td><td>belt</td></tr>
<tr><td>trousers</td><td></td><td>trousers</td></tr>
<tr><td>socks</td><td></td><td>socks</td></tr>
</tbody>
</table>
<p><b>Read it backwards:</b> socks, trousers, belt, shoes. That works, and it always does. A thing is written down only after everything that
comes after it. This is called a topological order. It tells in which order to install programs, to compute the cells of a spreadsheet, or to
take courses that build on each other.</p>
<p><b>And if it can't be done?</b> Say that somebody wants the shoes on before the trousers. Then you go from the trousers to the shoes and from
there to the trousers. You are not finished with them yet, so you have walked in a circle. This is how an installer notices that two programs
wait for each other.</p>

<h3 id="edge-types">Coming and Going</h3>
<p>Look at the clock when you enter a room and when you leave it for good. These two times tell you a lot. Here is a search with one-way
corridors, first from $a$ and then from $e$:</p>
<img src="img/dfs.svg" alt="a directed graph after a depth-first search, each vertex labelled with the times of entering and leaving: a 0/7, b 1/6, c 2/3, d 4/5, e 8/11, f 9/10. Tree edges a to b, b to c, b to d, e to f; back edges c to a and f to e; a forward edge a to d; cross edges d to c and e to d" style="display: block; width: 65%; margin: 2em auto;"/>
<p>You were in $b$ from $1$ to $6$. In this time you entered and left $c$ and $d$, so both are behind $b$. The times are like brackets. One pair
is inside another one or beside it, but they never cross.</p>
<p><b>Every corridor is of one of four kinds.</b> It leads into</p>
<ul>
<li>a room without a mark. This is a tree edge.</li>
<li>a room that you are still inside. This is a back edge, and it means that there is a circle.</li>
<li>a room behind you that you have already left. This is a forward edge.</li>
<li>a room that you left before you came here. This is a cross edge.</li>
</ul>
<p>If you can use the corridors in both directions, there are only the first two kinds.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Mark a room when you put it on the list,</b> and not when you get there. Otherwise it gets on the list once for every door.</p>
<p><b>Don't let a function call itself a million times.</b> Depth first is easy to write like that, but in a long row of rooms most languages run
out of memory for the calls. Keep a list of your own instead, with the room and the door that comes next. The code here does this.</p>
<p><b>It is fast.</b> You look at every room once and at every corridor from both ends. With a million rooms and two million corridors, breadth
first took half a second and depth first less than two. In general it takes $O(V + E)$ for $V$ rooms and $E$ corridors.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>breadth_first(s) {
  dist(s) <- 0
  waiting <- [s]
  while waiting is not empty {
    u <- take the oldest of waiting
    for each v next to u, if dist(v) is not set {
      dist(v) <- dist(u) + 1
      parent(v) <- u
      add v to waiting
    }
  }
}

# call it for every room that has no mark yet
depth_first(u) {
  mark u as entered
  for each v that u leads to {
    if v has no mark: depth_first(v)
    else if v is not finished: there is a circle
  }
  mark u as finished
  # read backwards, this is the order
  write down u
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the maze in both ways. The red room is the one where you are, and the blue
ones are waiting. Or get dressed, or draw a maze of your own.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let bdG = null, bdTr = [], bdK = 0, bdMode = 'bfs';
function bdLoad() {
    const { names, E } = gdParse(document.getElementById('bdedges').value, false), dir = document.getElementById('bddir').checked;
    const s = names.indexOf(document.getElementById('bds').value.trim());
    bdG = { names, E, dir, s: s < 0 ? 0 : s, adj: buildAdj(names.length, E.map(([u, v]) => [u, v]), dir) };
    return names.length > 0;
}
function bdRun(mode) {
    if (!bdLoad()) { document.getElementById('bdout').textContent = 'Enter some edges.'; return; }
    bdMode = mode; bdTr = [];
    if (mode === 'bfs') bfs(bdG.names.length, bdG.adj, bdG.s, bdTr);
    else {   // start the search from the chosen vertex, then the rest in order
        const n = bdG.names.length, perm = [bdG.s].concat([...Array(n).keys()].filter(v => v !== bdG.s)), inv = [];
        perm.forEach((v, i) => inv[v] = i);
        const adj = perm.map(v => bdG.adj[v].map(([w, id]) => [inv[w], id])), tr = [];
        dfs(n, adj, bdG.dir, tr);
        bdTr = tr.map(e => Object.assign({}, e, { u: perm[e.u], v: e.v === undefined ? undefined : perm[e.v], from: e.from === undefined ? undefined : perm[e.from] }));
    }
    bdK = 0; bdDraw();
}
function bdStep(d) { if (!bdTr.length) return; bdK = Math.max(0, Math.min(bdTr.length - 1, bdK + d)); bdDraw(); }
function bdEnd() { if (!bdTr.length) return; bdK = bdTr.length - 1; bdDraw(); }
function bdDraw() {
    const { names, E, dir } = bdG, n = names.length, nm = v => escapeHtml(names[v]);
    let html, msg;
    if (bdMode === 'bfs') {
        const st = bdTr[bdK], q = new Set(st.queue), tree = new Set();
        st.parent.forEach((p, v) => { if (p >= 0) tree.add(bdG.adj[p].find(([w]) => w === v)[1]); });
        html = gdDraw(names, E, { directed: dir, edgeColor: i => tree.has(i) ? 'black' : 'gray', edgeDash: i => !tree.has(i),
            nodeStroke: v => v === st.u ? 'red' : q.has(v) ? 'blue' : 'black', nodeFill: v => st.dist[v] < 0 ? 'white' : '#e8eeff' });
        const seen = st.dist.map((d, v) => d >= 0 ? nm(v) + ' ' + d : null).filter(Boolean);
        msg = 'Step ' + (bdK + 1) + ' of ' + bdTr.length + ': go to <b>' + nm(st.u) + '</b>, distance ' + st.dist[st.u] + '. Waiting: ' + (st.queue.length ? st.queue.map(nm).join(' ') : 'nobody') +
            '.<br/>Distances: ' + seen.join(', ') + (bdK === bdTr.length - 1 && seen.length < n ? '; unreachable: ' + names.map((_, v) => v).filter(v => st.dist[v] < 0).map(nm).join(' ') : '') + '.';
    } else {
        const disc = [], fin = [], type = [], stack = [];
        for (let k = 0; k <= bdK; k++) {
            const e = bdTr[k];
            if (e.ev === 'discover') { disc[e.u] = e.time; stack.push(e.u); if (e.id !== undefined) type[e.id] = 'tree'; }
            else if (e.ev === 'finish') { fin[e.u] = e.time; stack.pop(); }
            else type[e.id] = e.type;
        }
        const col = { tree: 'black', back: 'red', forward: 'blue', cross: 'gray' }, e = bdTr[bdK], top = stack[stack.length - 1];
        html = gdDraw(names, E, { directed: dir, edgeColor: i => type[i] ? col[type[i]] : '#cccccc', edgeDash: i => type[i] === 'cross',
            edgeLabel: i => type[i] && type[i] !== 'tree' ? type[i] : '',
            nodeStroke: v => v === top ? 'red' : 'black', nodeFill: v => fin[v] !== undefined ? '#dddddd' : disc[v] !== undefined ? '#e8eeff' : 'white' });
        const what = e.ev === 'discover' ? 'enter <b>' + nm(e.u) + '</b> at time ' + e.time + (e.from !== undefined ? ' from ' + nm(e.from) : ', a new start')
            : e.ev === 'finish' ? 'leave <b>' + nm(e.u) + '</b> for good at time ' + e.time
            : nm(e.u) + (dir ? ' → ' : ' – ') + nm(e.v) + ' is a <b>' + e.type + '</b> edge' + (e.type === 'back' ? ', so there is a circle' : '');
        msg = 'Step ' + (bdK + 1) + ' of ' + bdTr.length + ': ' + what + '. Inside: ' + (stack.length ? stack.map(nm).join(' ') : 'nothing') + '.<br/>Times: ' +
            names.map((_, v) => v).filter(v => disc[v] !== undefined).sort((a, b) => disc[a] - disc[b]).map(v => nm(v) + ' ' + disc[v] + '/' + (fin[v] !== undefined ? fin[v] : '–')).join(', ') + '.';
        if (bdK === bdTr.length - 1) {
            const cyc = type.some(t => t === 'back');
            const order = names.map((_, v) => v).sort((a, b) => fin[b] - fin[a]);
            msg += '<br/>' + (cyc ? 'There is a circle.' : dir ? 'There is no circle. Backwards from the last one you left: <b>' + order.map(nm).join(', ') + '</b>.' : 'There is no circle.');
        }
    }
    document.getElementById('bdout').innerHTML = html + '<p>' + msg + '</p>';
}
function bdExample(edges, dir, s) { document.getElementById('bdedges').value = edges; document.getElementById('bddir').checked = dir; document.getElementById('bds').value = s; bdRun(dir ? 'dfs' : 'bfs'); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="bdedges" rows="3" cols="60">s a, s b, a c, b c, b d, c e, d e, d f, e g, f g, g h, a b</textarea><br/>
  <label><input type="checkbox" id="bddir"/> one-way</label>
  <label>start in <input id="bds" size="4" value="s"/></label>
  <button onClick="bdRun('bfs')">Breadth first</button>
  <button onClick="bdRun('dfs')">Depth first</button>
  <button onClick="bdStep(-1)">&larr;</button>
  <button onClick="bdStep(1)">&rarr;</button>
  <button onClick="bdEnd()">End</button>
  <button onClick="bdExample('a b, a d, b c, b d, c a, d c, e d, e f, f e', true, 'a')">One-way corridors</button>
  <button onClick="bdExample('trousers shoes, trousers belt, socks shoes', true, 'trousers')">Getting dressed</button>
  <div id="bdout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), edge types, low-links and strongly connected components.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TEC.1961.5219222">An Algorithm for Path Connections and Its Applications</a> - Lee (1961), breadth-first search for routing wires.</li>',
 '<li>The Shortest Path Through a Maze - Moore (1959), Proceedings of an International Symposium on the Theory of Switching, Harvard University Press.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 20, with the parenthesis theorem and edge classification.</li>',
]
page('bfs-dfs/index.html', 'Breadth-First and Depth-First Search', body, 'cores/bfs-dfs.js', demo_js, demo_html, "bdRun('bfs');", further)
