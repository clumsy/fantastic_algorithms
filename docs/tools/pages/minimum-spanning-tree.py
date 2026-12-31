import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In the 1920s Otakar Borůvka was asked how to bring electricity to the towns of Moravia with as little cable as possible. Every town must be connected, and a loop would be a
waste. His answer: every town picks the shortest line to another town, and then every connected group does the same.</p>
<p>The same question comes up with water pipes and computer networks. It also comes up where nobody lays a cable, for example when you want to sort customers or photos into
groups of similar ones.</p>
<p>Robert Prim and Joseph Kruskal found two other answers in the 1950s. All three always take what is cheapest at the moment. Usually that is a mistake, but here it isn't.</p>
<p>I like it because the three look so different, and one argument is enough for all of them.</p>

<h3 id="seven-villages">Seven Villages</h3>
<p>Seven villages need electricity. These cables are possible, and the numbers are their lengths. Go through them from the shortest to the longest, and lay each one unless its two villages are connected
already:</p>
<table class="steps">
<thead><tr><th>cable</th><th>length</th><th></th></tr></thead>
<tbody>
<tr><td>a d</td><td>5</td><td>lay it</td></tr>
<tr><td>c e</td><td>5</td><td>lay it</td></tr>
<tr><td>d g</td><td>6</td><td>lay it</td></tr>
<tr><td>a b</td><td>7</td><td>lay it</td></tr>
<tr><td>b e</td><td>7</td><td>lay it</td></tr>
<tr><td>b c</td><td>8</td><td>connected through e</td></tr>
<tr><td>e f</td><td>8</td><td>lay it</td></tr>
<tr><td></td><td class="result">38</td><td></td></tr>
</tbody>
</table>
<p>After six cables all seven villages are connected, and you can stop:</p>
<img src="img/tree.svg" alt="seven villages a to g and twelve possible cables with their lengths; the six cables of the cheapest net, a d 5, c e 5, d g 6, a b 7, b e 7 and e f 8, are red and are 38 long together" style="display: block; width: 75%; margin: 2em auto;"/>
<p>This is Kruskal's algorithm. The result is called a minimum spanning tree. To know at once whether two villages are connected, use <a href="../union-find/index.html">Union-Find</a>.</p>

<h3 id="the-cut-property">Why Is That the Cheapest?</h3>
<p>Divide the villages into two groups, any way you like, for example $a, d, g$ and the rest. Five cables lead from one group to the other. The shortest is $ab$ with $7$:</p>
<img src="img/cut.svg" alt="the same villages with a, d and g on a blue area; five cables cross its border, a b 7, b d 9, d e 15, e g 9 and f g 11, and the shortest, a b, is thick and red" style="display: block; width: 75%; margin: 2em auto;"/>
<p><b>It can always be in the cheapest net.</b> Suppose somebody has a net without it. Some other cable must connect the two groups there, say $bd$. Lay $ab$ as well and take $bd$ away. All the villages are still
connected, and the net has become cheaper.</p>
<p><b>That is all you need.</b> When Kruskal takes a cable, look at the group at one end of it and at everything else. Every shorter cable has been looked at before, so this is the shortest one that leads
out. So it is a right one. This is the cut property.</p>

<h3 id="three-algorithms">Two Other Ways</h3>
<p><b>Grow from one village.</b> Start in $a$ and always take the shortest cable that leads out of what you have. That is $ad$, $dg$, $ab$, $be$, $ec$ and $ef$. The net is the same, only the order is another
one. This is Prim's algorithm. It works like <a href="../dijkstra/index.html">Dijkstra's Algorithm</a>, but it takes the village that is nearest to the net and not the one nearest to the start.</p>
<p><b>Let everybody choose at once.</b> Each village takes its shortest cable. After that there are only two groups, $a, b, d, g$ and $c, e, f$. Then each group takes its shortest cable, and it is the same one
for both, $be$. This is Borůvka's algorithm. In every round the number of groups falls to half or less. It took $7$ rounds for $20{,}000$ villages.</p>
<p><b>Which one to take?</b> Kruskal is the shortest to write, and it is good when the cables are sorted already. Prim is good when nearly every village can be connected to every other. Borůvka is good when many computers
work together, because all the groups can choose at the same time. The first two take $O(E \log V)$ for $E$ cables and $V$ villages, and so does the third.</p>
<p><b>Be careful when two are equally long.</b> If every group chooses for itself, two of them might take different cables and make a loop. So agree on an order for equal ones, such as their place in the list.</p>

<h3 id="variants">What Else You Can Do with It</h3>
<p>The tree is useful for more than cables:</p>
<ul>
<li><b>Find groups.</b> Stop Kruskal earlier. If you stop with three groups left, you have divided everything into three clusters, and the gaps between them are as wide as possible.</li>
<li><b>Plan a round trip.</b> Walk around the tree and leave out the towns where you have been. If the direct way is never longer than a detour, this trip is at most twice as long as the best
one.</li>
<li><b>Avoid the narrow bridge.</b> Take the longest cables first instead of the shortest. Then on the way between any two places the weakest part is as strong as it can be.</li>
<li><b>Have a plan B.</b> The second cheapest net differs in a single cable. Try every cable that isn't in the net. It makes a loop, and there you take out the longest one. For the villages it is $39$.</li>
</ul>

<h3 id="what-it-is-not">What It Isn't</h3>
<p><b>It doesn't give you short ways.</b> From $c$ to $b$ you go through $e$ now, which is $12$, though the direct cable has $8$. For short ways take Dijkstra's algorithm.</p>
<p><b>It isn't safe.</b> If one cable breaks, the net falls into two parts. For safety you need loops.</p>
<p><b>You may not build new junctions.</b> For three towns in a triangle it can be cheaper to put a junction in the middle. Finding the best junctions is a much harder problem.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>kruskal(cables) {
  for (u, v) in cables, from the shortest on {
    if u and v are not connected yet {
      lay (u, v)
      connect u and v          # union-find
    }
  }
}

prim(start) {
  net <- {start}
  H <- heap with the cables of start
  while H is not empty {
    (u, v) <- the shortest of H
    if v is in net already: continue
    lay (u, v)
    add v to net, and its cables to H
  }
}

boruvka() {
  repeat until one group is left {
    each group finds its shortest cable to outside
    lay all of these
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the seven villages. Step through each of the three ways. Red cables are laid, and a dashed orange one was left out because
its villages are connected already.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let msG = null, msEv = [], msK = 0, msAlg = 'kruskal';
function msEvents(alg) {                 // each event: { take: [edge indices], skip: edge index or -1, note }
    const { names, E } = msG, n = names.length, ev = [], nm = v => escapeHtml(names[v]), en = i => nm(E[i][0]) + nm(E[i][1]) + ' ' + E[i][2];
    if (alg === 'kruskal') {
        const d = makeDSU(n), order = E.map((_, i) => i).sort((i, j) => E[i][2] - E[j][2] || i - j);
        for (const i of order) ev.push(d.union(E[i][0], E[i][1]) ? { take: [i], skip: -1, note: 'take ' + en(i) + ', the shortest that is left' } : { take: [], skip: i, note: 'skip ' + en(i) + ': its two villages are connected already' });
    } else if (alg === 'prim') {
        const inT = new Uint8Array(n);
        for (let s = 0; s < n; s++) {
            if (inT[s]) continue; inT[s] = 1;
            for (;;) {
                let b = -1; E.forEach(([u, v], i) => { if (inT[u] !== inT[v] && (b < 0 || edgeLess(E, i, b))) b = i; });
                if (b < 0) break;
                const x = inT[E[b][0]] ? E[b][1] : E[b][0]; inT[x] = 1;
                ev.push({ take: [b], skip: -1, note: 'take ' + en(b) + ', the shortest that leads out of the net of ' + nm(s) });
            }
        }
    } else {
        const d = makeDSU(n); let round = 0;
        for (;;) {
            const best = new Map();
            E.forEach(([u, v], i) => { const a = d.find(u), b = d.find(v); if (a === b) return; for (const c of [a, b]) if (!best.has(c) || edgeLess(E, i, best.get(c))) best.set(c, i); });
            const take = [...new Set(best.values())].filter(i => d.union(E[i][0], E[i][1]));
            if (!take.length) break;
            ev.push({ take, skip: -1, note: 'round ' + (++round) + ': every group takes its shortest cable, ' + take.map(en).join(', ') });
        }
    }
    return ev;
}
function msRun(alg) {
    const { names, E } = gdParse(document.getElementById('msedges').value, true), out = document.getElementById('msout');
    if (!names.length || E.some(e => !isFinite(e[2]))) { out.textContent = 'Write cables as "a b length", with commas between them.'; return; }
    msG = { names, E }; msAlg = alg || msAlg; msEv = msEvents(msAlg); msK = 0; msDraw();
}
function msStep(d) { if (!msG) return; msK = Math.max(0, Math.min(msEv.length, msK + d)); msDraw(); }
function msDraw() {
    const { names, E } = msG, n = names.length, taken = new Set(), last = msK ? msEv[msK - 1] : null;
    for (let k = 0; k < msK; k++) msEv[k].take.forEach(i => taken.add(i));
    const skip = last ? last.skip : -1, w = [...taken].reduce((s, i) => s + E[i][2], 0), done = msK === msEv.length, r = kruskal(n, E);
    const label = { kruskal: 'Kruskal', prim: 'Prim', boruvka: 'Borůvka' }[msAlg];
    let msg = label + ', step ' + msK + ' of ' + msEv.length + ': ' + (last ? last.note : 'nothing laid yet') + '. So far it is ' + w + ' long.';
    if (done) { const sb = n > 1 && r.components === 1 ? secondBest(n, E) : Infinity; msg += ' Done' + (r.components === 1 ? '' : ', but there are ' + r.components + ' parts that no cable connects') + '.' + (isFinite(sb) ? ' The second cheapest net is ' + sb + ' long.' : ''); }
    document.getElementById('msout').innerHTML = gdDraw(names, E, { edgeLabel: i => E[i][2], edgeColor: i => taken.has(i) ? 'red' : i === skip ? 'darkorange' : 'gray', edgeDash: i => i === skip }) + '<p>' + msg + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="msedges" rows="3" cols="60">a b 7, a d 5, b c 8, b d 9, b e 7, c e 5, d e 15, d g 6, e f 8, e g 9, f g 11, c f 12</textarea><br/>
  <button onClick="msRun('kruskal')">Kruskal</button>
  <button onClick="msRun('prim')">Prim</button>
  <button onClick="msRun('boruvka')">Borůvka</button>
  <button onClick="msStep(-1)">&larr;</button>
  <button onClick="msStep(1)">&rarr;</button>
  <button onClick="msStep(1e9)">End</button>
  <div id="msout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0002-9939-1956-0078686-7">On the Shortest Spanning Subtree of a Graph and the Traveling Salesman Problem</a> - Kruskal (1956).</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1957.tb01515.x">Shortest Connection Networks and Some Generalizations</a> - Prim (1957), Bell System Technical Journal.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0012-365X(00)00224-7">Otakar Borůvka on Minimum Spanning Tree Problem</a> - Nešetřil, Milková and Nešetřilová (2001), a translation of the 1926 papers with their history.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/201019.201022">A Randomized Linear-Time Algorithm to Find Minimum Spanning Trees</a> - Karger, Klein and Tarjan (1995).</li>',
]
page('minimum-spanning-tree/index.html', 'Minimum Spanning Trees: Kruskal, Prim and Borůvka', body, 'cores/minimum-spanning-tree.js', demo_js, demo_html, "msRun('kruskal'); msStep(1e9);", further)
