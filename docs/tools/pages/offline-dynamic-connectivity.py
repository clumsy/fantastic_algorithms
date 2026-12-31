import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You wear a shirt, a pullover and a coat. To take off the coat is easy. To take off the shirt and keep the coat on is not. You can only take off what you put on last.</p>
<p>Many programs are like that. "Undo" takes back the last step. But try to take back a step from an hour ago and keep everything that you did since.</p>
<p>Now suppose that you know today's weather, hour by hour. Then you can plan. What you need all day goes on first, and what you need only for an hour goes on last. So the next thing to take off is always the outer one.</p>
<p>This post does that with roads. Roads are opened and closed, and in between somebody asks whether you can get from one town to another. If you know the whole calendar beforehand, it becomes quite easy.</p>
<p>I like it because it never learns to take something away. It arranges things so that it never has to.</p>

<h3 id="seven-moments">Three Towns, Seven Moments</h3>
<p>There are three towns, and this is the calendar. "Ask" always means: can you get from $1$ to $3$?</p>
<table class="steps">
<thead><tr><th>moment</th><th>what happens</th><th>open roads</th><th>answer</th></tr></thead>
<tbody>
<tr><td>0</td><td>open 1-2</td><td>1-2</td><td></td></tr>
<tr><td>1</td><td>open 2-3</td><td>1-2, 2-3</td><td></td></tr>
<tr><td>2</td><td>ask</td><td>1-2, 2-3</td><td class="result">yes</td></tr>
<tr><td>3</td><td>close 1-2</td><td>2-3</td><td></td></tr>
<tr><td>4</td><td>ask</td><td>2-3</td><td class="result">no</td></tr>
<tr><td>5</td><td>open 1-3</td><td>2-3, 1-3</td><td></td></tr>
<tr><td>6</td><td>ask</td><td>2-3, 1-3</td><td class="result">yes</td></tr>
</tbody>
</table>
<p>When roads are only opened, <a href="../union-find/index.html">union-find</a> tells you at once which towns hang together. But at moment $3$ the road $1$-$2$ closes, although $2$-$3$ was opened after it. That is the shirt under the coat.</p>

<h3 id="lifetimes-on-a-segment-tree">When Is Each Road Open?</h3>
<p>Because you know the calendar, you can turn it round. Don't ask which roads are open at a moment. Ask at which moments a road is open:</p>
<img src="img/timeline.svg" alt="the seven moments from left to right; below them the road 1-2 is open during the first three, the road 2-3 from moment 1 to the end in two pieces, and the road 1-3 during the last two; the answers are yes, no, yes"/>
<p>$2$-$3$ is open from moment $1$ to moment $6$. In the picture it has two pieces, $1$ to $2$ and $3$ to $6$. Why?</p>
<p><b>Cut the day in halves.</b> The whole day is the first piece. Cut it into two halves, each half in two again, and so on down to single moments. This is a tree of pieces. A road that is open all morning belongs to the piece "morning". One that is open a bit longer belongs to "morning" and to a small piece after it.</p>
<p>So every road is a few pieces of the day, even if it is open for thousands of moments. For a million moments it is never more than about $40$.</p>

<h3 id="undoing-instead-of-deleting">Walk Through the Day</h3>
<p>Now walk through this tree. Begin with the whole day and go into the first half, then into its first half, and so on. There are three rules:</p>
<ul>
<li><b>You enter a piece.</b> Open all roads that belong to it.</li>
<li><b>You come to a single moment.</b> Exactly the right roads are open now. If somebody asks, answer.</li>
<li><b>You leave a piece.</b> Close the roads that you opened when you came in.</li>
</ul>
<p><b>What you opened last, you close first.</b> That is always true, because you leave the small piece before you leave the large one around it. So you only need "undo", and never a real "close".</p>
<p><b>Undo is easy for union-find.</b> To join two groups, one arrow is changed and one number for the size. Write both down on a pile. To undo, take them from the pile and put the old values back.</p>
<p>There is one thing that you must leave out. Usually union-find shortens its ways while it searches. That changes many arrows at once, and you would have to write them all down. So don't do it here. If you always hang the smaller group under the larger one, the ways stay short enough.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>The trick works with everything that can undo its last step:</p>
<ul>
<li><b>Networks.</b> A thousand cables were cut and mended last year. When was the network in one piece?</li>
<li><b>How many groups are there?</b> Union-find counts that along the way.</li>
<li><b>A rucksack.</b> Things are added to a list and taken off again. What is the best way to fill the rucksack at each moment? Adding a thing is easy, and taking it away is not.</li>
<li><b>Can the towns be divided into two teams</b> so that every road joins different teams? That can also be undone.</li>
</ul>
<p>$200{,}000$ openings, closings and questions about $10{,}000$ towns took about $150$ milliseconds.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>You must know the future.</b> If the next question depends on your last answer, this doesn't work. There are methods that need no calendar, but they are much longer and slower.</p>
<p><b>The same road twice.</b> A road can be opened, closed and opened again. Then it has two separate times. And if there are two roads between the same towns, the first closing ends only one of them.</p>
<p><b>Roads that never close</b> are open until the end of the calendar. Don't forget them.</p>
<p><b>If roads are only closed and never opened</b>, there is a simpler trick. Run the calendar backwards. Then they are only opened, and plain union-find is enough.</p>
<p>In books knowing everything beforehand is called offline, and undoing is a rollback. For $q$ moments and $n$ towns it takes $O(q \log q \log n)$ steps.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>answer_all(calendar) {
  for each road: find from when to when it is open
  cut that time into pieces of the tree,
    and note the road at each piece
  walk(the whole day)
}

walk(piece) {
  mark <- the height of the undo pile
  for each road noted at piece:
    join its two towns
  if piece is a single moment:
    answer what is asked there
  else {
    walk(first half of piece)
    walk(second half of piece)
  }
  undo until the pile is back at mark
}

join(a, b) {
  a, b <- the heads of their groups
  if a = b: return
  hang the smaller under the larger
  put that change on the pile
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write your own calendar, one line for each moment. <code>add 1 2</code> opens a road, <code>remove 1 2</code> closes it, <code>query 1 3</code> asks, and <code>count</code> says how many groups of towns there are. Towns have numbers from $0$ on.</p>
'''
demo_js = ESC + r'''

function odRun() {
    const lines = document.getElementById('odin').value.split('\n').map(s => s.trim()).filter(Boolean), out = document.getElementById('odout');
    try {
        const ops = lines.map(l => { const w = l.split(/\s+/); if (w[0] === 'count') return ['count']; if (!['add', 'remove', 'query'].includes(w[0]) || w.length !== 3) throw new Error('cannot read "' + l + '"'); return [w[0], Number(w[1]), Number(w[2])]; });
        let n = 1; ops.forEach(op => op.slice(1).forEach(v => { if (!Number.isInteger(v) || v < 0 || v > 999) throw new Error('there are towns 0 to 999'); n = Math.max(n, v + 1); }));
        const ans = offlineConnectivity(n, ops); let k = 0;
        out.innerHTML = '<ol start="0">' + ops.map(op => '<li><code>' + escapeHtml(op.join(' ')) + '</code>' + (op[0] === 'query' ? ': ' + (ans[k++] ? 'yes' : 'no') : op[0] === 'count' ? ': ' + ans[k++] + ' groups among ' + n + ' towns' : '') + '</li>').join('') + '</ol>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
'''
demo_html = r'''
<div id="demo">
  <p><textarea id="odin" rows="8" cols="24" oninput="odRun()">add 1 2
add 2 3
query 1 3
remove 1 2
query 1 3
add 1 3
query 1 3
count</textarea></p>
  <div id="odout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/data_structures/deleting_in_log_n.html">Deleting from a Data Structure in O(T(n) log n)</a> - cp-algorithms, the same offline technique for any structure with undo.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/502090.502095">Poly-logarithmic Deterministic Fully-dynamic Algorithms for Connectivity, Minimum Spanning Tree, 2-Edge, and Biconnectivity</a> - Holm, de Lichtenberg and Thorup (2001), Journal of the ACM: the online version.</li>',
]
page('offline-dynamic-connectivity/index.html', 'Offline Dynamic Connectivity: Union-Find with Rollback', body, 'cores/offline-dynamic-connectivity.js', demo_js, demo_html, 'odRun();', further)
