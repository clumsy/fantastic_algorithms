import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Knot fuses together into a net, each as long as the road it stands for,
and light one knot. The fire runs along all of them at the same speed. The
moment it reaches a knot is the length of the shortest way there. Dijkstra's
algorithm works out this fire without watching it burn: it jumps from one
knot that catches fire to the next.</p>
<p>Edsger Dijkstra found it in 1956. He later said that it took him about twenty minutes at a café in Amsterdam. He wanted
to show off a new computer by finding routes between Dutch cities. Route planners still build on it, and so do the machines that send
data through the internet.</p>
<p>I like it because you never have to wait for anything. And three sentences are enough to prove that it is right.</p>

<h3 id="a-net-of-fuses">A Net of Fuses</h3>
<p>Here are seven knots. The numbers say how many minutes each fuse burns. Somebody has lit $s$, and this is the net four minutes
later:</p>
<img src="img/fire.svg" alt="a net of seven knots s, a, b, c, d, e and t, four minutes after s was lit: s, a and b burn, half of the fuse from b to d has burnt, a third of the one from b to c, and shorter parts of those from a to d and from s to c; e and t are untouched" style="display: block; width: 85%; margin: 2em auto;"/>
<p>When does the fire reach $t$? You can find out with a list. Write down for every knot when you expect the fire there, and always go to
the knot that is next.</p>
<p><b>At minute $0$</b> only $s$ burns. From there the fire gets to $a$ at minute $2$, to $b$ at $5$ and to $c$ at $9$.</p>
<p><b>At minute $2$</b> it is at $a$. From $a$ to $b$ it needs one minute, and that makes $3$. This is sooner than $5$, so write down $3$
instead. And now you expect it at $d$ as well, at $2 + 7 = 9$. Go on like this:</p>
<table class="steps">
<thead><tr><th>minute</th><th>burns</th><th>new on the list</th></tr></thead>
<tbody>
<tr><td>0</td><td>s</td><td>a 2, b 5, c 9</td></tr>
<tr><td>2</td><td>a</td><td>b 3, d 9</td></tr>
<tr><td>3</td><td>b</td><td>c 6, d 5</td></tr>
<tr><td>5</td><td>d</td><td>e 7, t 10</td></tr>
<tr><td>6</td><td>c</td><td></td></tr>
<tr><td>7</td><td>e</td><td></td></tr>
<tr><td class="result">10</td><td class="result">t</td><td></td></tr>
</tbody>
</table>
<p>At $c$ there is nothing new. From there the fire would be at $e$ at minute $8$, but it comes at $7$ from the other side. It reaches $t$
at minute $10$, so the shortest way takes $10$ minutes.</p>

<h3 id="the-way-back">The Way Back</h3>
<p>And which way is it? Beside every time on your list, write where the fire comes from. Then go back from the end. It came to $t$
from $d$, to $d$ from $b$, to $b$ from $a$ and to $a$ from $s$. So the way is $s, a, b, d, t$.</p>
<p>In this way you get the shortest ways to all the knots at once. They make a tree, here in red. The blue numbers are the minutes:</p>
<img src="img/dijkstra.svg" alt="the same net with the shortest ways from s in red: s to a, a to b, b to c, b to d, d to e and d to t; the fire arrives at s at 0, a 2, b 3, d 5, c 6, e 7 and t 10; the direct fuse from s to c takes 9 and isn't used" style="display: block; width: 85%; margin: 2em auto;"/>
<p><b>What the books call it.</b> The knots are vertices, and the fuses are edges with a weight. A knot that burns is settled, and its number
never changes again. To write down a sooner time is to relax an edge.</p>

<h3 id="why-it-works">Why It Works</h3>
<p>At minute $3$ you go to $b$. Couldn't the fire get there even sooner, in some other way?</p>
<p><b>No.</b> All the ways that use only burning knots are on the list already. Another way would have to go through one of the other knots,
which don't burn yet. The fire gets to them at minute $9$ at the earliest, and that is too late.</p>
<p><b>In general</b> let $u$ be the next knot on the list, at time $d$. Any other way to $u$ leaves the burning part somewhere. The first knot
outside is on the list too, at time $d$ or later. The rest of the way takes no less than $0$, so it can't get to $u$ before $d$.</p>
<p><b>With a negative number it goes wrong.</b> Then the rest of the way may take less than $0$. Say that $s$ leads to $a$ in $2$ and to $b$ in
$3$, and $b$ leads to $a$ in $-2$. You go to $a$ at $2$ and never look at it again. But through $b$ it costs only $1$. You can watch this
in the demo.</p>
<p>For negative numbers take <a href="../bellman-ford/index.html">Bellman-Ford and Negative Cycles</a>. If you need many shortest ways, run it once
and use it to change the numbers so that none is negative. After that Dijkstra's algorithm works again.
<a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> does this.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Make the same net out of beads and strings, put it on a table, and lift it by $s$. One bead after the other leaves the table. In the end
each of them hangs on a chain of tight strings, exactly its shortest distance below $s$. The other strings are slack, and no shortest way
uses them. George Minty described this in 1957:</p>
<img src="img/strings.svg" alt="the example graph hung from s: each vertex hangs at its distance below s, 0 to 10 on a scale; the strings of the shortest-path tree are taut and red, the others are slack, dashed and sagging" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The beads leave the table in the same order in which the knots catch fire. But a string pulls both ways, so this doesn't work for one-way
roads.</p>

<h3 id="which-knot-is-next">Which Knot Is Next?</h3>
<p>Again and again you need the smallest time on the list. A <a href="../binary-heap/index.html">Binary Heap</a> finds it without looking at all
of them.</p>
<p><b>Leave the old times on the list.</b> When the time for $b$ went from $5$ to $3$, you would have to find the $5$ in the heap. It is easier to
leave it there and to add the $3$. At minute $5$ the old one turns up. But $b$ has burnt for a while by then, so throw it away. In our net
you write down ten times and throw away three.</p>
<p><b>What it costs.</b> Each fuse puts at most one time on the list from each end. For a net with $200{,}000$ knots and $800{,}000$ fuses it takes
about half a second. In general it takes $O((V + E) \log V)$ for $V$ knots and $E$ fuses.</p>
<p><b>If nearly every knot is tied to every other,</b> forget the heap. Look through all the knots for the next one, and it takes $O(V^2)$. In
theory a Fibonacci heap is best in both cases, with $O(E + V \log V)$. In practice it is seldom worth it.</p>

<h3 id="easier-nets">Easier Nets</h3>
<ul>
<li><b>All the fuses are equally long.</b> Then the times come in order by themselves, and a plain queue will do. This is
<a href="../bfs-dfs/index.html">Breadth-First Search</a>.</li>
<li><b>They take either $0$ or $1$.</b> Put a knot at the front of the queue for a $0$ and at the end for a $1$. This is
<a href="../zero-one-bfs/index.html">0-1 BFS</a>.</li>
<li><b>You only want to get to $t$.</b> Stop as soon as $t$ burns. If you can guess how far it is from a knot to $t$, as the crow flies for example,
look first where the whole way seems shortest. This is <a href="../a-star/index.html">A* Search</a>.</li>
</ul>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># no weight is negative
dijkstra(G, s) {
  dist(v) <- infinity for all v
  dist(s) <- 0
  H <- heap with (0, s)
  while H not empty {
    (d, u) <- pop H
    # an old time: u burns already
    if u is settled: continue
    settle u
    for each edge u -> v of weight w {
      if d + w < dist(v) {
        dist(v) <- d + w
        parent(v) <- u
        push (dist(v), v) on H
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the net from above, or write down one of your own. The red knot has just caught
fire, the gray ones burn already, and the blue ones are on the list. At the end the
shortest way is blue.</p>
<p>Then <em>break it</em>: take the entry that has waited longest, and not the
next one. Which knot will be settled too early? Make a guess before you
step through it.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let djG = null, djTr = [], djK = 0;
const djOff = (a, b) => Math.abs(a - b) > 1e-9;       // sums of decimals may differ in the last digit
function djRun() {
    const { names, E } = gdParse(document.getElementById('djedges').value, true), dir = document.getElementById('djdir').checked, out = document.getElementById('djout');
    if (!names.length) { out.textContent = 'Enter some edges.'; return; }
    if (E.some(e => !isFinite(e[2]))) { out.textContent = 'Weights must be numbers.'; return; }
    const s = Math.max(0, names.indexOf(document.getElementById('djs').value.trim())), t = names.indexOf(document.getElementById('djt').value.trim());
    const adj = weightedAdj(names.length, E, dir), negative = E.some(e => e[2] < 0), oldest = document.getElementById('djbreak').checked;
    djG = { names, E, dir, s, t, truth: negative || oldest ? trueDistances(names.length, adj, s) : null };
    djTr = []; djK = 0;
    if (negative && !djG.truth) { out.textContent = dir ? 'There is a cycle with a negative sum. You could go round for ever, so there is no shortest path.' : 'Without directions, a negative edge can be used back and forth for ever, so there is no shortest path. Tick "directed".'; return; }
    if (djG.truth) dijkstraBroken(names.length, adj, s, oldest, djTr); else dijkstra(names.length, adj, s, djTr);
    djDraw();
}
function djStep(d) { if (!djTr.length) return; djK = Math.max(0, Math.min(djTr.length - 1, djK + d)); djDraw(); }
function djEnd() { if (!djTr.length) return; djK = djTr.length - 1; djDraw(); }
function djDraw() {
    const { names, E, dir, s, t, truth } = djG, st = djTr[djK], nm = v => escapeHtml(names[v]), last = djK === djTr.length - 1;
    const settled = new Set(djTr.slice(0, djK + 1).map(x => x.u));
    const joins = ([a, b], p, v) => (a === p && b === v) || (!dir && a === v && b === p);
    const edgeOf = (p, v) => { const k = E.findIndex(e => joins(e, p, v) && st.dist[p] + e[2] === st.dist[v]); return k < 0 ? E.findIndex(e => joins(e, p, v)) : k; };
    const route = parent => pathTo(parent, s, t).map(nm).join(dir ? ' → ' : ' – ');
    const tree = new Set(), path = new Set();
    st.parent.forEach((p, v) => { if (p >= 0) tree.add(edgeOf(p, v)); });
    if (last && t >= 0 && st.dist[t] < Infinity && !(truth && djOff(truth.dist[t], st.dist[t]))) { const p = pathTo(st.parent, s, t); for (let i = 1; i < p.length; i++) path.add(edgeOf(p[i - 1], p[i])); }
    const html = gdDraw(names.map((x, v) => st.dist[v] < Infinity ? x + ' ' + st.dist[v] : x), E, { directed: dir,
        edgeColor: i => path.has(i) ? 'blue' : tree.has(i) ? 'red' : 'gray', edgeLabel: i => E[i][2],
        nodeStroke: v => v === st.u ? 'red' : !settled.has(v) && st.dist[v] < Infinity ? 'blue' : 'black', nodeFill: v => settled.has(v) ? '#dddddd' : 'white' });
    let msg = 'Step ' + (djK + 1) + ' of ' + djTr.length + ': settle <b>' + nm(st.u) + '</b> at distance ' + st.d + (truth && djOff(truth.dist[st.u], st.d) ? ', <b>too early</b>: there is a way of ' + truth.dist[st.u] : '') + (st.relaxed.length ? '; lowered ' + st.relaxed.map(v => nm(v) + ' to ' + st.dist[v]).join(', ') : '; nothing to lower') + '.';
    if (last) {
        msg += '<br/>Settled in order: ' + djTr.map(x => nm(x.u)).join(' ') + '.';
        const early = truth && djTr.find(x => djOff(truth.dist[x.u], x.d));
        if (early) msg += ' <b>' + nm(early.u) + '</b> was the first to be settled too early, at ' + early.d + ' and not at ' + truth.dist[early.u] + '.';
        else if (truth) msg += ' No harm this time: every vertex was settled at the right distance.';
        if (t >= 0 && truth && djOff(truth.dist[t], st.dist[t])) msg += ' So ' + nm(t) + ' gets <b>' + st.dist[t] + '</b>, which is <b>wrong</b>. The shortest path is ' + route(truth.parent) + ', length <b>' + truth.dist[t] + '</b>.';
        else if (t >= 0) msg += ' ' + (st.dist[t] < Infinity ? 'Shortest path to ' + nm(t) + ': ' + route(truth ? truth.parent : st.parent) + ', length <b>' + st.dist[t] + '</b>.' : nm(t) + ' is unreachable.');
    }
    document.getElementById('djout').innerHTML = html + '<p>' + msg + '</p>';
}
function djExample(edges, dir, s, t) { document.getElementById('djedges').value = edges; document.getElementById('djdir').checked = dir; document.getElementById('djs').value = s; document.getElementById('djt').value = t; djRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="djedges" rows="3" cols="60">s a 2, s b 5, s c 9, a b 1, a d 7, b c 3, b d 2, c e 2, d e 2, d t 5, e t 6</textarea><br/>
  <label><input type="checkbox" id="djdir"/> directed</label>
  <label>start <input id="djs" size="4" value="s"/></label>
  <label>target <input id="djt" size="4" value="t"/></label>
  <button onClick="djRun()">Run</button>
  <button onClick="djStep(-1)">&larr;</button>
  <button onClick="djStep(1)">&rarr;</button>
  <button onClick="djEnd()">End</button>
  <button onClick="djExample('s a 2, s b 3, b a -2, a t 1', true, 's', 't')">A negative edge</button>
  BREAK_IT
  <div id="djout"></div>
</div>'''.replace('BREAK_IT', break_it('djbreak', 'djRun()', '(d, u) <- pop H', '(d, u) <- the oldest in H'))
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01386390">A Note on Two Problems in Connexion with Graphs</a> - Dijkstra (1959), shortest paths and minimum spanning trees in three pages.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1787234.1787249">An Interview with Edsger W. Dijkstra</a> - Frana and Misa (2010), Communications of the ACM, where he tells how he designed it.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/28869.28874">Fibonacci Heaps and Their Uses in Improved Network Optimization Algorithms</a> - Fredman and Tarjan (1987), the $O(E + V \\log V)$ bound.</li>',
]
page('dijkstra/index.html', "Dijkstra's Algorithm", body, 'cores/dijkstra.js', demo_js, demo_html, 'djRun();', further)
