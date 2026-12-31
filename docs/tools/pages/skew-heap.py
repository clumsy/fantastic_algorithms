import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two hospitals merge. In each waiting room there is an order for who is most urgent. The numbers say how urgent, and 1 comes first. Now a single waiting room should become of the two, and it should still be clear at any moment who is next.</p>
<p>In an ordinary <a href="../binary-heap/index.html">heap</a> everybody has a fixed place in a row. If two of them are to be joined, everybody has to line up anew. With a thousand people in each that is a lot of work.</p>
<p>Here is another way. It only knows <b>one single move, joining two waiting rooms</b>. Everything else follows from that. If one person comes, that is a tiny waiting room of its own. If the most urgent one is called, two parts are left, and they are joined.</p>
<p>You need that where groups keep merging, for example in networks in which parts grow together.</p>
<p>I like it because the rule that keeps it in balance sounds like nonsense. Always swap left and right. And it works.</p>

<h3 id="meld">Joining Two Waiting Rooms</h3>
<p>Each person has at most two others below them, and those are never more urgent. So the most urgent stands at the top. In the first room there are 1, 5, 3, 9 and 7, in the second 2, 4 and 8:</p>
<img src="img/meld.svg" alt="two trees; on the left 1 at the top with 5 and 3 below it, and 9 and 7 below the 3; on the right 2 with 4 and 8; the way always to the right, 1, 3, 7 and 2, 8, is orange"/>
<p>Go in both of them from the top <b>always to the right</b>. In the first that is 1, 3, 7, and in the second 2, 8. Only these five have anything to do. Push the two rows together like two sorted piles of cards:</p>
<table class="steps words">
<thead><tr><th>on top are</th><th>more urgent</th><th>keeps on the left</th></tr></thead>
<tbody>
<tr><td>1 and 2</td><td>1</td><td>5</td></tr>
<tr><td>3 and 2</td><td>2</td><td>4</td></tr>
<tr><td>3 and 8</td><td>3</td><td>9</td></tr>
<tr><td>7 and 8</td><td>7</td><td>nobody</td></tr>
<tr><td>only 8</td><td>8</td><td>nobody</td></tr>
</tbody>
</table>
<p>So on the right there is now a long row, 1, 2, 3, 7, 8. If you left it like that, it would get longer each time, and soon everybody would stand in a single row. So comes the second rule. For each one you have been to, <b>swap left and right</b>:</p>
<img src="img/result.svg" alt="the tree after joining; the row 1, 2, 3, 7, 8 now runs down on the left and is blue; 5, 4 and 9 hang on the right"/>
<p>The long row is on the left now. Next time you go to the right again, and there you find only the 5. So the way is short.</p>

<h3 id="come-and-go">Come and Go</h3>
<p>The other two things are nearly for free:</p>
<ul>
<li><b>Somebody comes with number 6.</b> That is a waiting room with one person. Join it to the other.</li>
<li><b>The most urgent is called.</b> Take away the 1 at the top. Two parts are left, one with 2 and one with 5 at the top. Join them.</li>
</ul>

<h3 id="why-it-works">Why Does That Work?</h3>
<p>Blindly swapping looks careless. It may even happen that the way to the right gets long because of that. Then a single join takes long.</p>
<p>But it can't happen often. The way to the right is long only if many people stand there. After the join they all stand on the left. So a long way uses itself up. To build up a new one, many short joins are needed first.</p>
<p>So on average it is quick, no matter in which order people come. In a test with sixty-five thousand people it took 13 steps on average for each one who came or went.</p>
<p>There is an older brother that is more careful. It writes down for everybody how far it is to the end, and swaps only if that is necessary. That needs one more number for each. Here you need none.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether queues have to be joined:</p>
<ul>
<li><b>Two queues become one again and again.</b> Take this.</li>
<li><b>Just one queue, people come and go.</b> Then take an ordinary heap. It is quicker, because everybody stands in one row in memory.</li>
<li><b>No single step may take long.</b> Then take the careful brother, the leftist heap.</li>
<li><b>Somebody suddenly gets more urgent.</b> With this one that isn't easy. See the queue used for <a href="../dijkstra/index.html">Dijkstra</a>.</li>
<li><b>You also want to know who is in the middle.</b> Then you need a search tree, such as a <a href="../treap/index.html">treap</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Always swap.</b> Not only if it seems useful. If you leave it out once, the promise doesn't hold any more.</p>
<p><b>Don't use the old rooms any more.</b> After joining, their people belong to the new one. Nobody may still be looking at the second one.</p>
<p><b>A very long way.</b> If the program calls itself for each step, a single long way may be too much for it. Then write it as a loop.</p>
<p><b>Equal numbers.</b> Decide which one comes first. Here it makes no difference to the rest.</p>
<p>Daniel Sleator and Robert Tarjan published it in 1986. It is a relative of the <a href="../splay-tree/index.html">splay tree</a>, which also keeps itself in order without writing anything down.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>join(a, b) {
  if one of them is empty: return the other
  if b's top is more urgent: swap a and b
  rest <- join(a.right, b)
  a.right <- a.left          # swap left and right
  a.left <- rest
  return a
}

come(room, x)     = join(room, x alone)
call_next(room)   = the top, and what is left is
                    join(room.left, room.right)
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the waiting room after the two have been joined. Let somebody come with a number of your own, or ten at once, and call the most urgent. Then join it with another room. How many steps does it take on average?</p>
'''
demo_js = ESC + r'''

let sh, shOps, shMsg;
function shReset() {
    sh = new SkewHeap(); shOps = 0;
    sh.root = new SkewNode(1); sh.root.left = new SkewNode(5); sh.root.right = new SkewNode(3); sh.root.right.left = new SkewNode(9); sh.root.right.right = new SkewNode(7);
    const B = new SkewHeap(); B.root = new SkewNode(2); B.root.left = new SkewNode(4); B.root.right = new SkewNode(8); B.size = 3; sh.size = 5;
    sh.meldWith(B); shOps = 1; shMsg = 'The two waiting rooms from above have been joined'; shRender(sh.stats.steps);
}
function shAct(op) {
    const before = sh.stats.steps;
    if (op === 'push') { const k = parseInt(document.getElementById('shkey').value, 10); if (!Number.isFinite(k)) return; sh.push(k); shMsg = 'Somebody with number ' + k + ' has come'; }
    else if (op === 'rand') { for (let i = 0; i < 10; i++) sh.push(Math.floor(Math.random() * 100)); shOps += 9; shMsg = 'Ten more have come'; }
    else if (op === 'pop') { if (!sh.size) return; shMsg = 'Number ' + sh.pop() + ' has been called'; }
    else if (op === 'meld') { const o = new SkewHeap(); for (let i = 0; i < 8; i++) o.push(Math.floor(Math.random() * 100)); const before2 = sh.stats.steps; sh.meldWith(o); shMsg = 'Another room with 8 people has been joined on'; shOps++; shRender(sh.stats.steps - before2); return; }
    shOps++; shRender(sh.stats.steps - before);
}
function shRender(last) {
    const nodes = [], edges = []; let x = 0, H = 0;
    const walk = (t, d) => { if (!t) return null; H = Math.max(H, d); const l = walk(t.left, d + 1); const me = { t, x: x++, d }; nodes.push(me); const r = walk(t.right, d + 1); if (l) edges.push([me, l]); if (r) edges.push([me, r]); return me; };
    walk(sh.root, 0);
    const W = 660, dx = Math.min(40, (W - 20) / Math.max(1, x)), dy = 40, R = Math.min(14, dx * 0.45);
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="' + R + '" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + Math.max(8, R * 0.8) + '">' + m.t.key + '</text>');
    document.getElementById('sh').innerHTML = svg + '</svg><p>' + escapeHtml(shMsg) + '. ' + (sh.size ? 'There ' + (sh.size === 1 ? 'is 1 person' : 'are ' + sh.size + ' people') + ' waiting, and number ' + sh.peek() + ' is next. ' : 'Nobody is waiting. ') + 'That took ' + last + (last === 1 ? ' step' : ' steps') + '. On average it has been ' + (sh.stats.steps / Math.max(1, shOps)).toFixed(1) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>number <input type="number" id="shkey" value="6" style="width: 5em;" /></label>
  <button onClick="shAct('push')">Somebody comes</button>
  <button onClick="shAct('rand')">Ten come</button>
  <button onClick="shAct('pop')">Call the next one</button>
  <button onClick="shAct('meld')">Join another room</button>
  <button onClick="shReset()">Start again</button>
  <div id="sh"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0215004">Self-Adjusting Heaps</a> - Sleator and Tarjan (1986), the paper that introduced skew heaps and their amortised analysis.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Skew_heap">Skew heap</a> - Wikipedia, with the top-down iterative meld.</li>',
]
page('skew-heap/index.html', 'Skew Heaps', body, 'cores/skew-heap.js', demo_js, demo_html, 'shReset();', further)
