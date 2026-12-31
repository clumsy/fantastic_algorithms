import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four friends plan a chess evening. Ann and Cleo have time for two games each, Bob and Dan only for one. Not every pair is equally keen to play each other. Which games should they play, so that the evening is as nice as possible?</p>
<p>If everybody played only once, you would be looking for the best pairs. For that there is a <a href="../weighted-matching/index.html">well-known way</a>. But here two of them may play twice, and it doesn't fit any more.</p>
<p>It nearly fits, though. With a small trick you turn the question into the old one. You invite Ann twice.</p>
<p>The same question comes up when servers can take only so many connections, when people may join up to three teams, or when a town may have two roads at most.</p>
<p>I like it because you don't need a new method. You only put the old question differently.</p>

<h3 id="four-friends">Four Friends</h3>
<p>For each game they have agreed how much they look forward to it, from $1$ to $10$. The simplest way is to begin with the nicest game and go on until nothing fits any more:</p>
<table class="steps words">
<thead><tr><th>game</th><th>joy</th><th>nicest first</th><th>the best</th></tr></thead>
<tbody>
<tr><td>Ann and Cleo</td><td>9</td><td>yes</td><td class="result">yes</td></tr>
<tr><td>Bob and Cleo</td><td>5</td><td>yes</td><td></td></tr>
<tr><td>Ann and Bob</td><td>4</td><td>no, Bob is busy</td><td class="result">yes</td></tr>
<tr><td>Cleo and Dan</td><td>4</td><td>no, Cleo is busy</td><td class="result">yes</td></tr>
<tr><td>Ann and Dan</td><td>1</td><td>yes</td><td></td></tr>
<tr><td><b>together</b></td><td></td><td>15</td><td class="result">17</td></tr>
</tbody>
</table>
<p>So taking the nicest first isn't best. The game of Bob and Cleo spoils two others. With ten friends and forty games you can no longer see such things at a glance.</p>

<h3 id="invite-twice">Invite Ann Twice</h3>
<p>Ann may play two games. So pretend that there are two Anns, and each plays once. The same with Cleo. Now everybody plays once at most, and we have the old question.</p>
<p>But something goes wrong. The first Ann plays the first Cleo, and the second Ann plays the second Cleo. That gives $9 + 9 = 18$ points, more than the best plan. Only they would have played the same game twice, and that wasn't the idea.</p>
<p>So each game may take place only once. How do you say that, if all you can do is form pairs?</p>

<h3 id="the-gadget">A Table for Each Game</h3>
<p>For each game put up a table with two chairs. On one chair only an Ann may sit, on the other only a Bob. If they don't play, the two chairs are pushed together. <b>So the chairs form pairs too, with a person or with each other:</b></p>
<img src="img/gadget.svg" alt="the table for the game of Ann and Bob twice; on the left the two chairs are joined with each other, 16 points, and both Anns and Bob are free; on the right the first Ann is joined with the left chair and Bob with the right one, 12 and 12, and the second Ann is free"/>
<p>There is only one table for Ann and Cleo, so they can play only once. Now the points have to be chosen so that nobody cheats. Take the joy in the game four times for chairs that are pushed together, and three times for each person on a chair:</p>
<table class="steps words">
<thead><tr><th>game with joy 4</th><th>points</th></tr></thead>
<tbody>
<tr><td>they don't play</td><td>16</td></tr>
<tr><td>they play</td><td class="result">12 + 12 = 24</td></tr>
<tr><td>one sits there alone</td><td>12</td></tr>
</tbody>
</table>
<p>To sit there alone is never worth it, since pushing the chairs together gives more. And to play gives $8$ more than not to play, always twice the joy. So whoever gets the most points also has the best evening.</p>

<h3 id="size-and-alternatives">What Does It Cost?</h3>
<p>Our evening becomes a question with sixteen things to pair up, six people and ten chairs. In general there is one for each game that somebody may play, and two for each possible game.</p>
<p>So it is good for small numbers. If someone may play a thousand games, you would have to invite them a thousand times. For that there are other methods, but they are much harder to write.</p>
<p>I compared the result on $1{,}500$ small random evenings with trying out every plan. It was the best each time.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on who may play with whom:</p>
<ul>
<li><b>Anybody with anybody, and some may do it several times.</b> Take this.</li>
<li><b>Everybody once at most.</b> See <a href="../weighted-matching/index.html">the best pairs</a>.</li>
<li><b>There are two sides, students and courses for example.</b> Then it is much simpler and quicker. See <a href="../min-cost-flow/index.html">the cheapest flow</a>.</li>
<li><b>Good is good enough.</b> Then take the nicest first. That always gives at least half of the best.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>At most, not exactly.</b> Here nobody has to play. If everybody must play exactly as often as they can, look for pairs in which nobody and no chair is left over. Sometimes that isn't possible at all.</p>
<p><b>No joy below zero.</b> Leave out games that nobody likes. They can never help.</p>
<p><b>Round trips come apart.</b> If each town is to have exactly two roads, you often get several small rounds and not one large one. Still, the length is useful. No single round can be shorter.</p>
<p>William Tutte thought of the tables with the chairs in 1954, for a slightly different question. In books it is called b-matching, because $b$ stands for how often each may play.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_games(people, games) {
  for each person p
    invite p as often as p may play
  for each game of p and q with joy w {
    put up two chairs x and y
    x and y can be pushed together:    4 * w points
    each p can sit on x:               3 * w points
    each q can sit on y:               3 * w points
  }
  find the pairs with the most points
  return all games where x and y are both taken
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>In each entry stand two people and their joy in the game. Below it you say who may play how often, and what holds for all the others. Next to each person you see how many games they play and how many they could. What changes if Bob gets time for a second game?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bmRandom() {
    const n = 9, out = new Map(), caps = [];
    for (let i = 0; i < 16; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(Math.min(u, v) + ' ' + Math.max(u, v), 1 + Math.floor(Math.random() * 9)); }
    for (let v = 0; v < n; v++) caps.push(v + ' ' + Math.floor(Math.random() * 4));
    document.getElementById('bmedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    document.getElementById('bmcaps').value = caps.join(', ');
    bmRun();
}
function bmRun() {
    const { names, E } = gdParse(document.getElementById('bmedges').value, true), out = document.getElementById('bmout');
    const def = Math.max(0, Math.floor(+document.getElementById('bmdef').value) || 0), b = names.map(() => def);
    document.getElementById('bmcaps').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(([v, c]) => { const i = names.indexOf(v); if (i >= 0 && c !== undefined) b[i] = Math.max(0, Math.floor(+c) || 0); });
    if (E.some(e => !(e[2] >= 0) || !Number.isInteger(e[2]))) { out.textContent = 'The joy has to be a whole number, 0 or more.'; return; }
    if (b.reduce((s, x) => s + x, 0) + 2 * E.length > 400) { out.textContent = 'That is too much for this page. It would need more than 400 people and chairs.'; return; }
    const loops = E.map(([u, v]) => u === v), edges = E.filter((_, i) => !loops[i]), idx = E.map((_, i) => i).filter(i => !loops[i]);
    const r = bMatching(names.length, b, edges), on = new Set(r.chosen.map(i => idx[i])), deg = names.map(() => 0);
    r.chosen.forEach(i => { deg[edges[i][0]]++; deg[edges[i][1]]++; });
    // each vertex's chosen edges out of its capacity, just outside the circle gdDraw puts it on
    const n = names.length, usage = names.map((_, v) => { const a = 2 * Math.PI * v / Math.max(1, n) - Math.PI / 2;
        return '<text x="' + (210 + 178 * Math.cos(a)) + '" y="' + (194 + 178 * Math.sin(a)) + '" text-anchor="middle" font-size="11" fill="' + (deg[v] === b[v] && b[v] > 0 ? 'blue' : 'gray') + '">' + deg[v] + '/' + b[v] + '</text>'; }).join('');
    out.innerHTML = gdDraw(names, E, { edgeColor: i => on.has(i) ? 'blue' : 'gray', edgeLabel: i => E[i][2], nodeStroke: v => deg[v] === b[v] && b[v] > 0 ? 'blue' : 'black' }).replace('</svg>', usage + '</svg>') +
        '<p>The best evening has ' + r.chosen.length + ' game' + (r.chosen.length === 1 ? '' : 's') + ', in blue, with a joy of ' + r.total + '. Whoever plays as often as possible has a blue ring. To find it, ' +
        r.gadget.vertices + ' people and chairs were paired up.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bmedges" rows="3" cols="60">A C 9, B C 5, A B 4, C D 4, A D 1</textarea><br/>
  <label>how often <input id="bmcaps" size="20" value="A 2, C 2"/></label>
  <label>all others <input id="bmdef" size="2" value="1"/></label><br/>
  <button onClick="bmRun()">Find the best games</button>
  <button onClick="bmRandom()">Other friends</button>
  <div id="bmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.4153/CJM-1954-033-3">A Short Proof of the Factor Theorem for Finite Graphs</a> - Tutte (1954), the reduction to perfect matching.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(87)90178-5">A Polynomial Algorithm for b-Matchings: An Alternative Approach</a> - Anstee (1987).</li>',
]
page('b-matching/index.html', 'b-Matching', body, 'cores/b-matching.js', demo_js, demo_html, 'bmRun();', further)
