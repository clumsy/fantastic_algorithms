import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are giving a party, and five friends want to help. There are five jobs, the bar, the grill, the music, the door and the dishes. But not everybody can do everything. Four of them have found a job. Bob can only do the bar, and Ann is standing there already.</p>
<p>Is Bob out of luck? Not yet. Perhaps Ann can do something else. And if somebody is there already, perhaps they can move over too.</p>
<p>That is the whole art. You look for a chain of people who each move one place, until the last one finds a free job. Then everybody moves at once, and one more has something to do.</p>
<p>It is the same question with pupils and seats in courses, with tasks and machines, or with taxis and passengers.</p>
<p>I like it because nobody loses a job. In every chain there is only one who gains one.</p>

<h3 id="augmenting-paths">Five Helpers</h3>
<p>Give everybody the first free job they can do. Then Bob is left over, and nobody wants to do the dishes:</p>
<table class="steps words">
<thead><tr><th>who</th><th>can do</th><th>at first</th><th>in the end</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>bar, grill</td><td>bar</td><td class="result">grill</td></tr>
<tr><td>Bob</td><td>bar</td><td>nothing</td><td class="result">bar</td></tr>
<tr><td>Cleo</td><td>grill, music, dishes</td><td>grill</td><td class="result">dishes</td></tr>
<tr><td>Dan</td><td>music</td><td>music</td><td>music</td></tr>
<tr><td>Eve</td><td>door</td><td>door</td><td>door</td></tr>
</tbody>
</table>
<p>Follow the chain. Bob takes the bar from Ann. Ann takes the grill from Cleo. Cleo could go to the music, but Dan is there and can't do anything else. So she takes the dishes, which are free:</p>
<img src="img/phase1.svg" alt="five friends on the left and five jobs on the right; thick lines show who does what at first; the red chain goes from Bob to the bar, to Ann, to the grill, to Cleo and to the dishes"/>
<p>Now swap along the chain. What was a possibility becomes a job, and what was a job becomes a possibility again. At first there were two thick lines in the chain, now there are three:</p>
<img src="img/phase2.svg" alt="the same friends and jobs after the swap; Ann has the grill, Bob the bar, Cleo the dishes, Dan the music and Eve the door"/>
<p>And if no such chain exists any more? <b>Then nobody can do better.</b> No matter how cleverly you begin anew, you won't place more people.</p>

<h3 id="phases">Many Chains at Once</h3>
<p>You could search for one chain after the other. With a thousand helpers you would walk through all possibilities a thousand times. It goes faster if you look for many chains in one go, and for the <em>short</em> ones first. A round goes like this:</p>
<ul>
<li>Begin with all who have no job, at the same time. In the first step you reach the jobs they can do, then the people who have those jobs, then the jobs that those can do, and so on. As soon as you meet a free job, stop. Now you know how long the shortest chains are.</li>
<li>Then collect as many chains of this length as you can, without using anybody twice. Swap along all of them.</li>
</ul>
<p>In the example the first round has the shortest chains there are. Ann takes the bar, Cleo the grill, Dan the music and Eve the door. The second round finds the long one with Bob.</p>
<p><b>Why are so few rounds enough?</b> After each round the shortest chain is longer than before. But long chains need many people, and nobody is in two of them. Among ten thousand people there is room for a hundred chains of a hundred people, and no more. So soon there are hardly any left.</p>
<p>I tried it with a hundred thousand helpers, each of whom could do three jobs. It took five rounds and a seventh of a second.</p>

<h3 id="konig">How to Convince Your Friends</h3>
<p>Suppose that two are left without a job. They don't believe that you couldn't do better. Can you prove it in one sentence?</p>
<p>Take three helpers. Ann and Bob can only do the bar. Cleo can do the bar and the grill. You can place two of them. Now say: "Every possibility on my list has to do with the bar or with Cleo." Look at the list, and it is true. So each pair uses up the bar or Cleo, and there can't be more than two.</p>
<p>The astonishing thing is that you can <em>always</em> find such a sentence. If the best you can do is seven pairs, then there are seven people and jobs that have to do with everything on the list. The demo shows them in blue.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are many ways to pair things up, and the names are easily mixed up:</p>
<ul>
<li><b>Only "can" or "can't", and as many pairs as possible.</b> Take this.</li>
<li><b>Some pairs are better than others.</b> Then it is about the best sum. See the <a href="../hungarian/index.html">Hungarian method</a>.</li>
<li><b>Both sides have wishes.</b> Then nobody should want to run away with somebody else's partner. That is <a href="../gale-shapley/index.html">stable matching</a>.</li>
<li><b>There are no two sides.</b> Anybody can go with anybody, for example in a tennis tournament. Then you need <a href="../blossom/index.html">Edmonds' blossoms</a>.</li>
<li><b>They come one after the other, and you must decide at once.</b> See <a href="../online-matching/index.html">matching without knowing the future</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>First come, first served isn't enough.</b> It places at least half of what is possible, but often no more. The chains bring the rest.</p>
<p><b>One job for several people.</b> If you need three at the bar, write the bar down three times. With large numbers it is better to treat it as a <a href="../dinic/index.html">flow</a>.</p>
<p><b>Long chains.</b> If the function calls itself for each step, a chain with a hundred thousand people can be too deep for the computer. Then keep the way in a list of your own.</p>
<p>In books the helpers and jobs are the two sides of a bipartite graph, and a chain is an augmenting path. The sentence that convinces your friends is a vertex cover, and Dénes Kőnig proved in 1931 that it always exists. The rounds were found by John Hopcroft and Richard Karp in 1973.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>round() {
  # how far is everybody from somebody without a job?
  level(u) <- 0 for all without a job
  walk from them: u -> a job u can do
    -> the one who has it, who gets level(u) + 1
  stop at the level where a free job turns up
  for each u without a job: move(u)
}

move(u) {
  for each job v that u can do {
    w <- the one who has v
    if v is free
      or (level(w) = level(u) + 1 and move(w)) {
        u gets v
        return true
    }
  }
  forget u for this round
  return false
}

repeat round() until no free job turns up
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair is somebody and a job they can do. Go through the rounds step by step. Then take away "Cleo dishes" and see who stays without a job, and which people and jobs prove it.</p>
'''
demo_js = ESC + r'''

const HK_CODE = ['nobody has a job', 'round: how far is everybody from a free one?', '  for each u without a job:', '    if there is a chain from u: move over', '    else: forget u for this round', 'no chain is left'];
let hkPlayer = null;
function hkDrawStep(f) {
    const { L, R, adj } = hkPlayer, W = 360, dy = 34, H = 30 + dy * Math.max(L.length, R.length), xl = 80, xr = 280, yl = i => 22 + i * dy, r = 13;
    const onPath = new Set(f.path.map(([u, v]) => u + ',' + v));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a bipartite graph and its matching">';
    adj.forEach((vs, u) => vs.forEach(v => {
        const m = f.matchL[u] === v, p = onPath.has(u + ',' + v);
        svg += '<line x1="' + xl + '" y1="' + yl(u) + '" x2="' + xr + '" y2="' + yl(v) + '" stroke="' + (p ? 'darkorange' : m ? 'red' : 'gray') + '" stroke-width="' + (p || m ? 3 : 1) + '"/>';
    }));
    L.forEach((s, i) => {
        svg += '<circle cx="' + xl + '" cy="' + yl(i) + '" r="' + r + '" fill="white" stroke="black"' + (f.matchL[i] < 0 ? ' stroke-dasharray="3,2"' : '') + '/><text x="' + (xl - 20) + '" y="' + (yl(i) + 5) + '" text-anchor="end" font-size="16">' + escapeHtml(s) + '</text>';
        if (f.line === 1 && f.dist[i] >= 0) svg += '<text x="' + xl + '" y="' + (yl(i) + 5) + '" text-anchor="middle" font-size="15" fill="blue">' + f.dist[i] + '</text>';
    });
    R.forEach((s, i) => svg += '<circle cx="' + xr + '" cy="' + yl(i) + '" r="' + r + '" fill="white" stroke="black"' + (f.matchR[i] < 0 ? ' stroke-dasharray="3,2"' : '') + '/><text x="' + (xr + 20) + '" y="' + (yl(i) + 5) + '" text-anchor="start" font-size="16">' + escapeHtml(s) + '</text>');
    return svg + '</svg>';
}

function hkRandom() {
    const n = 9, out = [];
    for (let u = 0; u < n; u++) { const k = 1 + Math.floor(Math.random() * 2); for (let j = 0; j < k; j++) out.push('Ann Bob Cleo Dan Eve Finn Gus Hal Ivy'.split(' ')[u] + ' ' + 'bar grill music door dishes tickets coats lights photos'.split(' ')[Math.floor(Math.random() * n)]); }
    document.getElementById('hkedges').value = [...new Set(out)].join(', ');
    hkRun();
}
function hkRun() {
    const L = [], R = [], li = {}, ri = {}, E = [];
    document.getElementById('hkedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).filter(p => p.length === 2).forEach(([a, b]) => {
        if (!(a in li)) { li[a] = L.length; L.push(a); } if (!(b in ri)) { ri[b] = R.length; R.push(b); }
        E.push([li[a], ri[b]]);
    });
    const adj = L.map(() => []); E.forEach(([u, v]) => { if (!adj[u].includes(v)) adj[u].push(v); });
    if (!hkPlayer) hkPlayer = new Player(document.getElementById('hkplayer'), { code: HK_CODE, frames: [], draw: hkDrawStep });
    hkPlayer.L = L; hkPlayer.R = R; hkPlayer.adj = adj;            // read by hkDrawStep
    hkPlayer.load(hopcroftKarpSteps(L.length, R.length, adj, u => L[u]).frames);
    const st = { phases: 0 }, { size, matchL, matchR } = hopcroftKarp(L.length, R.length, adj, st), cover = vertexCover(L.length, adj, matchL, matchR);
    const cl = new Set(cover.left), cr = new Set(cover.right);
    const W = 360, dy = 34, H = 30 + dy * Math.max(L.length, R.length), xl = 80, xr = 280, yl = i => 22 + i * dy, r = 13;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    adj.forEach((vs, u) => vs.forEach(v => { const m = matchL[u] === v; svg += '<line x1="' + xl + '" y1="' + yl(u) + '" x2="' + xr + '" y2="' + yl(v) + '" stroke="' + (m ? 'red' : 'gray') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; }));
    const node = (x, y, s, inCover, free, side) => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (inCover ? 'blue' : 'black') + '" stroke-width="' + (inCover ? 2.5 : 1) + '"' + (free ? ' stroke-dasharray="3 2"' : '') + '/><text x="' + (x + 20 * side) + '" y="' + (y + 5) + '" text-anchor="' + (side < 0 ? 'end' : 'start') + '" font-size="16">' + escapeHtml(s) + '</text>';
    L.forEach((s, i) => svg += node(xl, yl(i), s, cl.has(i), matchL[i] < 0, -1));
    R.forEach((s, i) => svg += node(xr, yl(i), s, cr.has(i), matchR[i] < 0, 1));
    const pairs = L.map((s, i) => matchL[i] >= 0 ? escapeHtml(s) + '–' + escapeHtml(R[matchL[i]]) : null).filter(Boolean).join(', ');
    document.getElementById('hkout').innerHTML = svg + '</svg><p>' + size + ' of ' + L.length + (size === 1 ? ' has' : ' have') + ' a job after ' + st.phases + (st.phases === 1 ? ' round' : ' rounds') + ' (red). More is impossible, because everything on the list has to do with one of these ' + (cover.left.length + cover.right.length) + ' (blue): ' +
        [...cover.left.map(i => L[i]), ...cover.right.map(i => R[i])].map(escapeHtml).join(', ') + '.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="hkedges" rows="3" cols="52">Ann bar, Ann grill, Bob bar, Cleo grill, Cleo music, Cleo dishes, Dan music, Eve door</textarea><br/>
  <button onClick="hkRun()">Give out the jobs</button>
  <button onClick="hkRandom()">Other helpers</button>
  <p>Red lines are jobs that are given out, and a chain is orange. The number in a circle says how many steps somebody is away from one without a job. Dashed circles are still free.</p>
  <div id="hkplayer"></div>
  <div id="hkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0202019">An $n^{5/2}$ Algorithm for Maximum Matchings in Bipartite Graphs</a> - Hopcroft and Karp (1973), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/K%C5%91nig%27s_theorem_(graph_theory)">Kőnig\'s theorem</a> - Wikipedia, with the construction of the vertex cover from a matching.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Blossom_algorithm">Blossom algorithm</a> - Wikipedia, Edmonds\' method for graphs that are not bipartite.</li>',
]
page('hopcroft-karp/index.html', 'Hopcroft-Karp Matching', body, 'cores/hopcroft-karp.js', demo_js, demo_html, 'hkRun();', further)
