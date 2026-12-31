import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Eight people want to go climbing. You climb in pairs, and nobody climbs with somebody they don't know. Three pairs have formed. Ann and Hal are left over, and they have never met.</p>
<p>Is that the best you can do? Perhaps somebody can change partners, and somebody else after that, until all eight have one.</p>
<p>With helpers and jobs at a party <a href="../hopcroft-karp/index.html">this is easy</a>. There are two sides, and you go back and forth between them. Among climbers there are no sides. Anybody can go with anybody. And then three friends who all know each other are enough to lead you astray.</p>
<p>The same happens with players in a tournament, with people who share rooms, and with kidneys that are swapped between couples.</p>
<p>I like it because the difficult case disappears as soon as you squint. A ring of people simply becomes one person.</p>

<h3 id="the-trouble-with-odd-cycles">Eight Climbers</h3>
<p>The lines show who knows whom, and the thick ones are the pairs so far. Ann knows only Bob, and Hal knows only Dan:</p>
<img src="img/blossom.svg" alt="Ann knows Bob, Bob is paired with Cleo; Cleo, Dan, Eve, Finn and Gus know each other in a ring, with Dan and Eve and Finn and Gus paired; Hal knows Dan; Ann and Hal have no partner"/>
<p>So Ann takes Bob away from Cleo. Now Cleo needs somebody. She knows Dan and Gus, and both have a partner. Whom should she take? Try both:</p>
<table class="steps words">
<thead><tr><th></th><th>first try</th><th>second try</th></tr></thead>
<tbody>
<tr><td>Cleo takes</td><td>Dan</td><td>Gus</td></tr>
<tr><td>left over is</td><td>Eve</td><td>Finn</td></tr>
<tr><td>who takes</td><td>Finn</td><td>Eve</td></tr>
<tr><td>left over is</td><td>Gus</td><td>Dan</td></tr>
<tr><td>who takes</td><td>nobody</td><td class="result">Hal</td></tr>
</tbody>
</table>
<p>In the first try you end with Gus, and everybody he knows is taken. In the second you come round the other way, end with Dan, and Dan knows Hal. All eight have a partner.</p>
<p>That is the trouble. <b>In the first try you met Dan too, but at the wrong moment.</b> He was just being taken, so nobody asked him whom he knows. A computer that ticks off everybody it has seen would never come back to him, and would give up.</p>
<p>It only happens in rings with an odd number of people. In an even ring you meet everybody in the same role, whichever way you go.</p>

<h3 id="shrinking-blossoms">The Ring Is One Person</h3>
<p>Look at the five in the ring, Cleo, Dan, Eve, Finn and Gus. Bob has left, so there are five people without anybody else. Two pairs are possible among them, and one stays over. Which one?</p>
<p><b>Any of them.</b> If Dan is to stay over, take Eve with Finn and Gus with Cleo. If it is Eve, take the others. In an odd ring you can always do that.</p>
<p>So you needn't decide yet. Treat the five as a single person who is looking for a partner and knows everybody that any of the five knows:</p>
<img src="img/contracted.svg" alt="Ann, Bob, one large node for the five, and Hal, in a row"/>
<p>Now it is easy. Ann takes Bob, and the five take Hal. Only then do you open the ring again. It was Dan who knows Hal, so Dan goes with him. The others pair up round the ring, Cleo with Gus and Eve with Finn:</p>
<img src="img/augmented.svg" alt="the four pairs in the end, Ann and Bob, Cleo and Gus, Eve and Finn, Dan and Hal"/>
<p>A ring may also contain somebody who is a ring already. That doesn't matter. You put one into the other, and at the end you open them in turn.</p>

<h3 id="how-fast">How Fast Is It?</h3>
<p>For each person without a partner you search once. The code behind the demo needs nine milliseconds for $2{,}000$ people who know six others each.</p>
<p>When no search finds anything any more, you have as many pairs as possible. Whatever other pairs you had begun with, there couldn't be one more.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Ask first whether there are two sides. Then this one is more than you need:</p>
<ul>
<li><b>Helpers and jobs, pupils and seats.</b> Two sides, so there are no odd rings. Take <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>.</li>
<li><b>Anybody with anybody.</b> Take this.</li>
<li><b>You only want to know how many pairs.</b> Fill <a href="../tutte-matrix/index.html">a table with random numbers</a>. That is much less to write.</li>
<li><b>Some pairs are better than others.</b> Then the rings get a price too. See <a href="../weighted-matching/index.html">the best pairs</a>.</li>
<li><b>Everybody has a list of favourites.</b> Then nobody should want to run away. That is a <a href="../stable-roommates/index.html">different question</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't really build a smaller map.</b> It is enough to write down for each person in whose ring they are. Those with the same name on the note are treated as one.</p>
<p><b>Remember where you came from.</b> When you open a ring, you must know which way round to go. So write it down for both directions as soon as you find the ring.</p>
<p><b>A simple search with ticks often works.</b> That is the dangerous part. On most small examples it finds everything, and you notice the mistake only much later. Test it with rings of three and five.</p>
<p>Jack Edmonds found this in 1965. He called the ring a blossom and the way to it the stem. In the same paper he said for the first time what a "good" algorithm should be, one whose time doesn't explode when the task grows. We still use that today.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>search(ann) {            # somebody without a partner
  queue <- [ann]         # those who look for one
  for v in queue, for each w that v knows {
    if v and w are in the same ring, or partners:
      skip
    if w is one of those who look {
      # an odd ring: v and w both look for somebody
      b <- where their ways from ann part
      all in the ring: note that they belong to b
      put those into the queue who weren't in it
    } else if w is new {
      remember that w came from v
      if w has no partner: return the way to w
      put w's partner into the queue
    }
  }
  return nothing
}

for each v without a partner {
  way <- search(v)
  swap partners along the way
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair is two people who know each other. It starts with the eight climbers. Take away "Gus Cleo", so that the ring is broken, and see who is left over. The last number says how often a ring was treated as one person.</p>
'''
demo_js = ESC + r'''

function blRandom() {
    const n = 12, out = new Set(), who = 'Ann Bob Cleo Dan Eve Finn Gus Hal Ivy Jon Kim Leo'.split(' ');
    for (let i = 0; i < 18; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(who[Math.min(u, v)] + ' ' + who[Math.max(u, v)]); }
    document.getElementById('bledges').value = [...out].join(', ');
    blRun();
}
function blRun() {
    const names = [], id = {}, E = [];
    const vid = s => { if (!(s in id)) { id[s] = names.length; names.push(s); } return id[s]; };
    document.getElementById('bledges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(p => {
        if (p.length === 2 && p[0]) E.push([vid(p[0]), vid(p[1])]); else if (p.length === 1 && p[0]) vid(p[0]);
    });
    const n = names.length, trace = [], pairs = maxMatching(n, E, trace), mate = new Map();
    pairs.forEach(([u, v]) => { mate.set(u, v); mate.set(v, u); });
    const W = 420, cx = W / 2, cy = 190, R = 150, r = 15;
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="60%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    E.forEach(([u, v]) => { if (u === v) return; const m = mate.get(u) === v; svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (m ? 'red' : 'gray') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; });
    names.forEach((s, i) => svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="white" stroke="black"' + (mate.has(i) ? '' : ' stroke-dasharray="3 2"') + '/><text x="' + P[i][0] + '" y="' + (P[i][1] + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(s) + '</text>');
    document.getElementById('blout').innerHTML = svg + '</svg><p>' + pairs.length + (pairs.length === 1 ? ' pair' : ' pairs') + ' (red): ' + pairs.map(([u, v]) => escapeHtml(names[u]) + ' and ' + escapeHtml(names[v])).join(', ') + '. ' +
        (n === 2 * pairs.length ? 'Everybody has a partner.' : (n - 2 * pairs.length) + ' of ' + n + (n - 2 * pairs.length === 1 ? ' stays' : ' stay') + ' alone (dashed), and it can\'t be done better.') + ' Rings treated as one person: ' + trace.length + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bledges" rows="3" cols="60">Ann Bob, Bob Cleo, Cleo Dan, Dan Eve, Eve Finn, Finn Gus, Gus Cleo, Dan Hal</textarea><br/>
  <button onClick="blRun()">Find partners</button>
  <button onClick="blRandom()">Other people</button>
  <div id="blout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.4153/CJM-1965-045-4">Paths, Trees, and Flowers</a> - Edmonds (1965), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321941.321942">An Efficient Implementation of Edmonds\' Algorithm for Maximum Matching on Graphs</a> - Gabow (1976), the $O(V^3)$ version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1980.12">An $O(\\sqrt{|V|} \\cdot |E|)$ Algorithm for Finding Maximum Matching in General Graphs</a> - Micali and Vazirani (1980).</li>',
]
page('blossom/index.html', "Edmonds' Blossom Algorithm", body, 'cores/blossom.js', demo_js, demo_html, 'blRun();', further)
