import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Imagine a railway that branches again and again, but nowhere runs in a circle. At every station some people are waiting. A train goes from one station to another. How many people will get on?</p>
<p>You could go from station to station and count. But on a railway with a hundred thousand stations that may take very long. And the railway keeps changing. Today a track is taken out, tomorrow another one is laid.</p>
<p>So we want three things, and all of them quickly. <b>Take a track out. Lay a new one. Say how many people are waiting along the way.</b></p>
<p>In truth it is mostly about computers joined by cables, or about how much water can still flow through a net of pipes. There such questions come up all the time.</p>
<p>I like it because the switches do the work. They simply stay as the last train left them.</p>

<h3 id="preferred-paths">Ten Stations</h3>
<p>On our railway there are ten stations, and to keep it simple, as many people wait at each as its number says. Where the track branches there is a switch. It points to one of the branches. The last train went from 1 to 8, so all the switches on this way point to 8.</p>
<p>If you follow the switches, the railway falls into lines. In the left picture they are thick:</p>
<ul>
<li>1, 2, 4, 8 with 15 people</li>
<li>3, 6, 10 with 19 people</li>
<li>5, 9 with 14 people</li>
<li>7 alone</li>
</ul>
<p><b>For each line we know the sum.</b> Now a train goes from 1 to 10. How many people get on?</p>
<table class="steps words">
<thead><tr><th>line</th><th>which part of it</th><th>people</th></tr></thead>
<tbody>
<tr><td>3, 6, 10</td><td>all of it</td><td>19</td></tr>
<tr><td>1, 2, 4, 8</td><td>only the beginning, up to 1</td><td>1</td></tr>
<tr><td></td><td>together</td><td class="result">20</td></tr>
</tbody>
</table>
<p>That was two lines in place of four stations. On a large railway it is perhaps ten lines in place of fifty thousand stations.</p>

<h3 id="access">The Train Sets the Switches</h3>
<p>While the train goes, it sets the switches. At station 1 the switch now points to 3. So the line to 8 is cut off there, and the line 3, 6, 10 is joined on:</p>
<img src="img/paths.svg" alt="the railway twice; on the left, after a train to 8, the lines 1 2 4 8 in orange, 3 6 10 in blue and 5 9 in purple are thick; on the right, after a train to 10, the orange line is 1 3 6 10, and 2 4 8 has become a line of its own"/>
<p>The next train to 10 or to 6 then has just a single line to look at. But isn't it possible that every train has to turn a great many switches? Once, yes. But a switch only has to be turned if somebody goes a different way than last time. You can show that on average it is only a few, no matter where the trains go. With a hundred thousand stations it is seldom more than twenty.</p>

<h3 id="link-cut-evert">Take Out, Lay, Turn Round</h3>
<p>With the switches the rest is easy:</p>
<ul>
<li><b>Take out the track between 2 and 4.</b> Send a train to 4. Then 2 and 4 are neighbours on one line. Cut the line there.</li>
<li><b>Lay a track from 7 to 4.</b> Hang the piece with 4 below 7. No line changes, because no switch points there yet.</li>
<li><b>Are two stations connected?</b> Go from each of them up to the first station. If it is the same one, they are.</li>
<li><b>From 9 to 10.</b> Until now every train began at station 1. So take hold of the railway at 9 and lift it up. Now 9 is at the top and everything else hangs below it. For that you only have to turn round one line, from 1 to 9. Then send a train to 10.</li>
</ul>

<h3 id="lines-as-trees">How Is a Line Stored?</h3>
<p>A line has to be cut and joined quickly, and you must be able to ask for the sum of its beginning. A plain list can't do that. A <a href="../splay-tree/index.html">splay tree</a> can. There each line is a small tree of its own, in which whatever was used last is at the top.</p>
<p>Turning a line round is done with a note. It says "read this backwards", and it lies at the top until somebody looks underneath. Even for a line with fifty thousand stations it is only this one note.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what changes:</p>
<ul>
<li><b>Tracks come and go, and you ask about ways.</b> Take this.</li>
<li><b>The tracks stay, only the numbers of people change.</b> Then take <a href="../heavy-light/index.html">main roads and side roads</a>. That is easier to write and quicker.</li>
<li><b>Tracks are only laid, and you only ask whether two stations are connected.</b> <a href="../union-find/index.html">Union-find</a> is enough.</li>
<li><b>All changes are known beforehand.</b> Then you can <a href="../offline-dynamic-connectivity/index.html">sort them by time</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>No circles.</b> Before you lay a track, look whether the two stations are connected already. If they are, there would be a circle, and then it doesn't work any more.</p>
<p><b>Only ask about ways.</b> "How many people wait at all the stations below 3?" is a different question. For that you have to remember more.</p>
<p><b>Read the notes first.</b> Whenever you go into a line, look whether there is a "read backwards" at the top, and pass it on. This is where most mistakes are made.</p>
<p><b>Bring the sums up to date.</b> After each cut and each join the top of the line has to be added up anew.</p>
<p>Daniel Sleator and Robert Tarjan found this in the early 1980s, and the splay tree along with it. In books, sending a train is called "access", and lifting the railway "evert".</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>send_train(v) {                # from the top to v
  below <- nothing
  w <- v
  while w exists {
    bring w to the top of its line
    cut off what comes after w, and join below there
    below <- this line
    w <- the station this line hangs on
  }
}

lift(u)       { send_train(u); turn its line round }
people(u, v)  { lift(u); send_train(v)
                return the sum of the line }
lay(u, v)     { lift(u); hang u below v }
take_out(u, v) { lift(u); send_train(v)
                cut the line between u and v }
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the railway from above. Thick tracks of one colour belong to one line, and the dashed ones are where no switch points. Send a train from 1 to 10 and see which lines have changed. Then from 9 to 10. Take out a track and lay it somewhere else.</p>
'''
demo_js = ESC + r'''

const LC_N = 10, lcEdges = new Set();
let lc, lcMsg;
const lcKey = (u, v) => Math.min(u, v) + '-' + Math.max(u, v);
function lcReset() {
    lc = new LinkCut(LC_N + 1, Array.from({ length: LC_N + 1 }, (_, i) => i)); lcEdges.clear();
    [[1, 2], [2, 4], [4, 8], [1, 3], [3, 6], [3, 7], [2, 5], [5, 9], [6, 10]].forEach(([u, v]) => { lc.link(v, u); lcEdges.add(lcKey(u, v)); });
    lc.evert(1); lc.access(8); lcMsg = 'The last train went from 1 to 8'; lcRender();
}
function lcRead() { const u = parseInt(document.getElementById('lcu').value, 10), v = parseInt(document.getElementById('lcv').value, 10); return (u >= 1 && u <= LC_N && v >= 1 && v <= LC_N) ? [u, v] : null; }
function lcAct(op) {
    const uv = lcRead(); if (!uv) { lcMsg = 'The stations are 1 to ' + LC_N; lcRender(); return; }
    const [u, v] = uv;
    if (op === 'link') { if (lc.link(u, v)) { lcEdges.add(lcKey(u, v)); lcMsg = 'There is now a track between ' + u + ' and ' + v; } else lcMsg = u + ' and ' + v + ' are connected already, so it would become a circle'; }
    else if (op === 'cut') { if (lc.cut(u, v)) { lcEdges.delete(lcKey(u, v)); lcMsg = 'The track between ' + u + ' and ' + v + ' is gone'; } else lcMsg = 'There is no track between ' + u + ' and ' + v; }
    else if (op === 'conn') lcMsg = u + ' and ' + v + (lc.connected(u, v) ? ' are' : ' are not') + ' connected';
    else lcMsg = lc.connected(u, v) ? 'From ' + u + ' to ' + v + ' ' + lc.pathSum(u, v) + ' people get on' : 'There is no way from ' + u + ' to ' + v;
    lcRender();
}
function lcRender() {
    // group vertices by splay tree (preferred path) without touching the structure
    const group = v => { while (!lc.isRoot(v)) v = lc.par[v]; return v; };
    const adj = Array.from({ length: LC_N + 1 }, () => []);
    lcEdges.forEach(e => { const [u, v] = e.split('-').map(Number); adj[u].push(v); adj[v].push(u); });
    const pos = {}, seen = new Set(), levels = []; let col = 0;
    for (let s = 1; s <= LC_N; s++) {
        if (seen.has(s)) continue;
        const order = [[s, 0]]; seen.add(s);
        for (let i = 0; i < order.length; i++) { const [v, d] = order[i]; adj[v].sort((a, b) => a - b).forEach(w => { if (!seen.has(w)) { seen.add(w); order.push([w, d + 1]); } }); }
        const byDepth = {}; order.forEach(([v, d]) => (byDepth[d] = byDepth[d] || []).push(v));
        const width = Math.max(...Object.values(byDepth).map(a => a.length));
        Object.entries(byDepth).forEach(([d, vs]) => vs.forEach((v, i) => pos[v] = [col + (i + 0.5) * width / vs.length, +d]));
        col += width + 0.5;
    }
    const palette = ['darkorange', 'blue', 'purple', 'teal', 'brown', 'magenta', 'olive', 'navy', 'gray', 'black'], colors = {};
    let nc = 0;
    const W = 660, dx = Math.min(60, (W - 20) / Math.max(1, col)), dy = 56, px = v => 10 + pos[v][0] * dx, py = v => 22 + pos[v][1] * dy;
    const H = Math.max(...Object.values(pos).map(p => p[1]));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (44 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    lcEdges.forEach(e => {
        const [u, v] = e.split('-').map(Number), gu = group(u), same = gu === group(v);
        if (same && !(gu in colors)) colors[gu] = palette[nc++ % palette.length];
        svg += '<line x1="' + px(u) + '" y1="' + py(u) + '" x2="' + px(v) + '" y2="' + py(v) + '" stroke="' + (same ? colors[gu] : 'gray') + '" stroke-width="' + (same ? 3 : 1) + '"' + (same ? '' : ' stroke-dasharray="4 3"') + '/>';
    });
    for (let v = 1; v <= LC_N; v++) svg += '<circle cx="' + px(v) + '" cy="' + py(v) + '" r="13" fill="white" stroke="black"/><text x="' + px(v) + '" y="' + (py(v) + 4) + '" text-anchor="middle" font-size="12">' + v + '</text>';
    document.getElementById('lc').innerHTML = svg + '</svg><p>' + escapeHtml(lcMsg) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>from <input type="number" id="lcu" value="1" min="1" max="10" style="width: 4em;" /></label>
  <label>to <input type="number" id="lcv" value="10" min="1" max="10" style="width: 4em;" /></label>
  <button onClick="lcAct('sum')">Send a train</button>
  <button onClick="lcAct('conn')">Connected?</button>
  <button onClick="lcAct('cut')">Take out the track</button>
  <button onClick="lcAct('link')">Lay a track</button>
  <button onClick="lcReset()">Start again</button>
  <div id="lc"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0022-0000(83)90006-5">A Data Structure for Dynamic Trees</a> - Sleator and Tarjan (1983), the original paper, with the application to maximum flow.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3828.3835">Self-Adjusting Binary Search Trees</a> - Sleator and Tarjan (1985), which also shows how splaying simplifies dynamic trees, the version used here.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Link/cut_tree">Link/cut tree</a> - Wikipedia.</li>',
]
page('link-cut-tree/index.html', 'Link-Cut Trees', body, 'cores/link-cut-tree.js', demo_js, demo_html, 'lcReset();', further)
