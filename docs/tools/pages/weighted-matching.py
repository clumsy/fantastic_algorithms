import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four people come to the chess club. Every possible game has a mark for how interesting it would be. Whom do you put at which board, so that the evening is as good as possible?</p>
<p>The best game first, of course. That sounds sensible. But then the two others are left over, and perhaps they have never got on with each other. One very good game has spoilt two good ones.</p>
<p>With four people you try it out. With five hundred there are more possibilities than you can write down. Still, a computer finds the best evening in a fifth of a second, and it can prove that there is no better one.</p>
<p>The same question comes up when players are paired by strength, when a postman has to walk some streets twice, and when a quantum computer repairs its own mistakes.</p>
<p>I like it because everybody simply names a price, and in the end the prices tell you who plays whom.</p>

<h3 id="greedy-and-the-lp">Four Players</h3>
<p>Ann would play a good game with Bob, mark $2$. Bob and Cleo would play a very good one, mark $3$. Cleo and Dan would get a $2$ again. The others don't want to play each other.</p>
<img src="img/weighted.svg" alt="the four players in a row, twice; above, the best game first, Bob and Cleo with 3, and Ann and Dan are left over; below, Ann with Bob and Cleo with Dan, 2 and 2, which makes 4"/>
<p>If you take the best game first, you get $3$, and Ann and Dan watch. If you leave it out, you get two games and $4$ in all.</p>
<p>You see that it is the best. But how could you <em>prove</em> it to somebody? With the names of all possibilities, that would take for ever in a large club.</p>

<h3 id="duals-and-blossoms">Everybody Names a Price</h3>
<p>Let everybody say what their evening is worth. There is one rule. <b>For any two who could play, their two prices together must be at least the mark of their game.</b></p>
<p>Then add up all prices. No evening can be better than this sum. Each game uses up two people, and it is never worth more than their two prices.</p>
<p>So push the prices down as far as the rule allows. Begin with half of the best mark for everybody, $1.5$:</p>
<table class="steps">
<thead><tr><th>Ann</th><th>Bob</th><th>Cleo</th><th>Dan</th><th>fits exactly</th><th>so</th></tr></thead>
<tbody>
<tr><td>1.5</td><td>1.5</td><td>1.5</td><td>1.5</td><td>Bob and Cleo, 3</td><td>they play</td></tr>
<tr><td>0.5</td><td>1.5</td><td>1.5</td><td>0.5</td><td>all three</td><td>they swap</td></tr>
</tbody>
</table>
<p>At first only one game fits exactly, Bob and Cleo. So they are a pair. Ann and Dan are left over, and they go down with their prices. At $0.5$ they fit exactly with Bob and with Cleo.</p>
<p>Now there is a <a href="../blossom/index.html">chain</a>, from Ann to Bob to Cleo to Dan. Everybody changes partners, and all four play. The prices add up to $0.5 + 1.5 + 1.5 + 0.5 = 4$, and the games are worth $4$ as well. <b>They meet. So it can't be better.</b></p>

<h3 id="three-friends">Three Who All Want to Play</h3>
<p>With three friends there is a problem. Each of the three games would be worth $1$. The cheapest prices are one half for each, $1.5$ in all. But only one game is possible, and it is worth $1$. The prices and the games don't meet.</p>
<p>So the rule needs an addition. A group of three may name a price <em>together</em>. Say $1$ for all three, and then each alone asks for $0$. This price counts for every game within the group. Now it is $1$ on both sides, and everything fits again.</p>
<p>The same is true for groups of five, of seven and so on, always with an odd number. Two games are possible among five people, so their common price counts twice. That is all you need, in the largest club too. While searching, you treat such a group as a single person.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>First look if you need something as heavy as this:</p>
<ul>
<li><b>Two sides, such as people and jobs.</b> Then there are no groups of three. Take the <a href="../hungarian/index.html">Hungarian method</a>.</li>
<li><b>All games are equally good, and you want as many as possible.</b> See <a href="../blossom/index.html">the eight climbers</a>.</li>
<li><b>Everybody has a list of favourites, and nobody should run away.</b> See <a href="../stable-roommates/index.html">sharing rooms</a>.</li>
<li><b>Anybody with anybody, and the sum counts.</b> Take this.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Somebody may be left over.</b> The best sum doesn't mean that all play. If you want as many games as possible first, add the same large number to every mark. Then one more game always counts for more.</p>
<p><b>You want the smallest sum.</b> For the postman it is the length of the detours. Take the length away from a large number, and look for the largest again.</p>
<p><b>Half numbers.</b> The prices go down in steps of a half. Double all marks at the beginning, and you never leave the whole numbers.</p>
<p><b>Don't write it yourself.</b> It is one of the longest programs on this site. In a competition or at work take a library, and check the result with the prices.</p>
<p>Jack Edmonds solved it in 1965. In books this is maximum weight matching. The prices are dual variables, and the groups with an odd number are blossoms.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_pairs(people, marks) {
  price[v] <- half of the best mark, for all v
  repeat {
    search for a chain from those without a partner,
      only along games that fit exactly
      (an odd ring counts as one person)
    if there is one: change partners along it
    else {
      those who are searching ask for d less,
      their partners on the way for d more,
        until another game fits exactly,
        or a ring has to be opened again,
        or somebody's price is 0: then stop
    }
  }
}

# a proof: sum of the prices = sum of the marks
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each entry is two people and the mark of their game. The best pairs are red, and the page also says what you get if you always take the best game first. Type "Ann Bob 2, Bob Cleo 3, Cleo Dan 2" for the evening of the post. Can you invent one where the difference is larger?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function wmRandom() {
    const n = 10, out = new Map(), who = 'Ann Bob Cleo Dan Eve Finn Gus Hal Ivy Jon'.split(' ');
    for (let i = 0; i < 18; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(who[Math.min(u, v)] + ' ' + who[Math.max(u, v)], 1 + Math.floor(Math.random() * 9)); }
    document.getElementById('wmedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    wmRun();
}
function wmRun() {
    const { names, E } = gdParse(document.getElementById('wmedges').value, true), out = document.getElementById('wmout');
    if (E.some(e => !(e[2] >= 0) || !Number.isInteger(e[2]))) { out.textContent = 'The marks must be whole numbers, 0 or more.'; return; }
    const r = maxWeightMatching(names.length, E), on = new Set(r.pairs.map(([u, v]) => u + '-' + v));
    // the heaviest copy of each matched pair is the one drawn red
    const best = {}; E.forEach(([u, v, w], i) => { const k = Math.min(u, v) + '-' + Math.max(u, v); if (!(k in best) || w > E[best[k]][2]) best[k] = i; });
    const used = new Set(); let greedy = 0;
    [...E].sort((a, b) => b[2] - a[2]).forEach(([u, v, w]) => { if (u !== v && !used.has(u) && !used.has(v)) { used.add(u); used.add(v); greedy += w; } });
    const matched = i => { const [u, v] = E[i], k = Math.min(u, v) + '-' + Math.max(u, v); return on.has(k) && best[k] === i; };
    out.innerHTML = gdDraw(names, E, { edgeColor: i => matched(i) ? 'red' : 'gray', edgeLabel: i => E[i][2] }) +
        '<p>The best evening is worth ' + r.total + ', with ' + r.pairs.length + (r.pairs.length === 1 ? ' game' : ' games') + ' (red): ' + r.pairs.map(([u, v]) => escapeHtml(names[u]) + ' and ' + escapeHtml(names[v])).join(', ') +
        '. With the best game first it would be ' + greedy + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="wmedges" rows="3" cols="60">Ann Bob 4, Bob Cleo 6, Cleo Gus 3, Cleo Dan 5, Dan Eve 6, Eve Finn 5, Finn Hal 2, Finn Bob 5</textarea><br/>
  <button onClick="wmRun()">Find the best pairs</button>
  <button onClick="wmRandom()">Another evening</button>
  <div id="wmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.6028/jres.069B.013">Maximum Matching and a Polyhedron with 0,1-Vertices</a> - Edmonds (1965), the weighted algorithm and the odd-set constraints.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/6462.6502">Efficient Algorithms for Finding Maximum Matching in Graphs</a> - Galil (1986), a survey of the weighted and unweighted algorithms.</li>',
]
page('weighted-matching/index.html', 'Maximum Weight Matching (Weighted Blossom)', body, 'cores/weighted-matching.js', demo_js, demo_html, 'wmRun();', further)
