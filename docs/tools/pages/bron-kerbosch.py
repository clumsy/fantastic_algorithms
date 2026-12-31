import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>At a party you look for groups in which everybody knows everybody. You begin with one person, add somebody who knows her, then somebody who knows both, until nobody fits any more. That gives you one group.</p>
<p>Now you want all of them, none forgotten and none twice. How do you keep track?</p>
<p>With three lists. Who is in the group, who could still join, and who has been tried already. That is all you need.</p>
<p>It isn't only for parties. Biologists look for proteins that all stick to each other. Chemists look for the largest part that two molecules have in common. And if you swap knowing and not knowing, you find the most appointments that don't get in each other's way.</p>
<p>Coen Bron and Joep Kerbosch published it in Eindhoven in 1973. It takes about ten lines.</p>
<p>I like it because one clever choice of a person saves most of the work.</p>

<h3 id="a-party-of-seven">A Party of Seven</h3>
<p>Ann, Bob, Cat, Dan, Eve, Finn and Gus are at the party. A line means that two people know each other:</p>
<img src="img/graph.svg" alt="seven people A to G; A, B, C and D all know each other and stand in a dashed blue box; C, D and E all know each other and stand in a dashed red triangle; E knows F, F knows G, and B knows G"/>
<p>There are five groups that can't take anybody else. They are $ABCD$, $CDE$, $EF$, $FG$ and $BG$. A pair counts too, if nobody knows both.</p>
<p>$ABC$ isn't one of them, because Dan fits in.</p>

<h3 id="three-sets">Three Lists</h3>
<p>Start with Ann. She knows $B$, $C$ and $D$, so only they can join:</p>
<table class="steps">
<thead><tr><th>in the group</th><th>could join</th><th>tried</th><th></th></tr></thead>
<tbody>
<tr><td>A</td><td>B, C, D</td><td></td><td></td></tr>
<tr><td>A, B</td><td>C, D</td><td></td><td></td></tr>
<tr><td>A, B, C</td><td>D</td><td></td><td></td></tr>
<tr><td>A, B, C, D</td><td></td><td></td><td class="result">complete</td></tr>
<tr><td>A, B, D</td><td></td><td>C</td><td>not complete</td></tr>
</tbody>
</table>
<p>With each new person the second list gets shorter. Keep only those who know the new one as well.</p>
<p><b>What is the third list for?</b> Look at the last row. We went back to $A, B$ and tried Dan without Cat. Nobody could join any more. But Cat is on the third list, so she knows everybody in the group. The group isn't complete, and the complete one was found before.</p>
<p><b>So the rule is simple.</b> If both lists are empty, you have a new group. If only the second is empty, you have seen it already.</p>

<h3 id="pivoting">Whom You May Skip</h3>
<p>For these seven people the search looks at $25$ groups to find five. Much of that is waste. $A, B, D$ and $A, C$ and $A, D$ all lead to nothing new.</p>
<p><b>Choose one person with many friends</b>, say Bob. He knows $A$, $C$, $D$ and $G$. Now think of any complete group. Can it consist only of friends of Bob? No, because then he would fit in too.</p>
<p>So every complete group contains Bob or somebody who doesn't know him. Those are only Eve and Finn. It is enough to begin with $B$, $E$ and $F$, and you can leave out the other four.</p>
<p>Do the same at every step, with the person who knows most of those who could still join. Then it takes $12$ groups instead of $25$. Among $50$ people where every second pair knows each other, it was $2{,}325$ instead of $9{,}867$, to find $1{,}033$ groups.</p>

<h3 id="how-many-can-there-be">How Many Can There Be?</h3>
<p>Seat $30$ people at ten tables of three. Nobody knows the others at his own table, but everybody knows all people at the other tables. Then you get a complete group whenever you take one person from each table. That makes $3^{10} = 59{,}049$ groups.</p>
<p>With $60$ people it is three and a half billion. It can't be worse than that, as Leo Moser and John Moon proved in 1965. And the search with the clever choice is never much slower than the list is long.</p>
<p><b>Real networks are kinder.</b> Most people know few others, compared to the size of a town. If you begin with the person who has the fewest friends, and go on with the fewest among the rest, you can do networks with millions of people.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Once you have all groups, you can answer more than one question:</p>
<ul>
<li><b>The largest group.</b> Take the largest from the list. If you want only that one, stop as soon as those in the group and those who could join are too few together.</li>
<li><b>A group where nobody knows anybody.</b> Swap lines and gaps, and do the same.</li>
<li><b>Two molecules.</b> Make a point for every pair of atoms that could match, and a line where two pairs fit together. The largest group is the largest common part.</li>
</ul>
<p><b>Don't expect a miracle.</b> If you need only one large group in a huge and dense network, no method is known that is always fast. Take a good one that you find by chance and improve it.</p>
<p>In books such a group is called a maximal clique, and the largest one is the maximum clique. The chosen person is the pivot. With it the search takes $O(3^{n/3})$ for $n$ people.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>groups(in, could, tried) {
  if could and tried are both empty:
    output in
  p <- the one in could or tried who knows
       the most people in could
  for each v in could who doesn't know p {
    groups(in + v,
           those in could who know v,
           those in tried who know v)
    move v from could to tried
  }
}

groups(nobody, everybody, nobody)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here is a new party. Go through its groups one by one, the largest first. Below you see how much work it was with the clever choice and without it. Take more people, and the difference gets larger.</p>
'''
demo_js = ESC + r'''

let bkG = null, bkI = 0;
function bkNew() {
    const n = Number(document.getElementById('bkn').value), p = Number(document.getElementById('bkp').value), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) E.push([u, v]);
    const adj = graphFromEdges(n, E), s1 = { calls: 0 }, s2 = { calls: 0 };
    const cl = bronKerbosch(adj, true, s1); bronKerbosch(adj, false, s2);
    cl.sort((a, b) => b.length - a.length);
    bkG = { n, E, cl, s1, s2, mis: maximumIndependentSet(adj) }; bkI = 0; bkDraw();
}
function bkNext() { if (bkG) { bkI = (bkI + 1) % bkG.cl.length; bkDraw(); } }
function bkDraw() {
    const { n, E, cl, s1, s2, mis } = bkG, c = new Set(cl[bkI]), P = i => [190 + 150 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 170 + 150 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 340" width="380" height="340" xmlns="http://www.w3.org/2000/svg">';
    for (const [u, v] of E) { const a = P(u), b = P(v), on = c.has(u) && c.has(v); svg += '<line x1="' + a[0].toFixed(1) + '" y1="' + a[1].toFixed(1) + '" x2="' + b[0].toFixed(1) + '" y2="' + b[1].toFixed(1) + '" stroke="' + (on ? 'blue' : '#999999') + '" stroke-width="' + (on ? 2.5 : 0.8) + '"/>'; }
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="11" fill="' + (c.has(i) ? '#dde6ff' : 'white') + '" stroke="' + (c.has(i) ? 'blue' : 'black') + '"/><text x="' + a[0].toFixed(1) + '" y="' + (a[1] + 4).toFixed(1) + '" font-size="11" text-anchor="middle">' + i + '</text>'; }
    document.getElementById('bkfig').innerHTML = svg + '</svg>';
    document.getElementById('bkout').textContent = cl.length + ' complete groups. This is number ' + (bkI + 1) + ' with ' + cl[bkI].length + (cl[bkI].length === 1 ? ' person: ' : ' people: ') + cl[bkI].slice().sort((x, y) => x - y).join(', ') +
        '. The largest group has ' + cl[0].length + ' people. At most ' + mis.length + ' can sit together where nobody knows anybody. The search looked at ' + s1.calls + ' groups, and without the clever choice at ' + s2.calls + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>people <select id="bkn" onchange="bkNew()"><option>8</option><option selected>12</option><option>16</option><option>20</option></select></label>
  <label>who know <select id="bkp" onchange="bkNew()"><option value="0.3">few others</option><option value="0.5" selected>half of the others</option><option value="0.7">most others</option></select></label>
  <button onClick="bkNew()">New party</button> <button onClick="bkNext()">Next group</button></p>
  <div id="bkfig"></div>
  <p id="bkout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/362342.362367">Algorithm 457: Finding All Cliques of an Undirected Graph</a> - Bron and Kerbosch (1973), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02760024">On Cliques in Graphs</a> - Moon and Moser (1965), Israel Journal of Mathematics: at most $3^{n/3}$ maximal cliques.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.tcs.2006.06.015">The Worst-Case Time Complexity for Generating All Maximal Cliques and Computational Experiments</a> - Tomita, Tanaka and Takahashi (2006), Theoretical Computer Science: the pivot rule and $O(3^{n/3})$.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1006.5440">Listing All Maximal Cliques in Sparse Graphs in Near-optimal Time</a> - Eppstein, Löffler and Strash (2010), the degeneracy order.</li>',
]
page('bron-kerbosch/index.html', 'Maximal Cliques by Bron-Kerbosch', body, 'cores/bron-kerbosch.js', demo_js, demo_html, 'bkNew();', further)
