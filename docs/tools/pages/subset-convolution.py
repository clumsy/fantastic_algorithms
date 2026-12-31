import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a book with recipes that use twenty ingredients between them. You go shopping, and you wonder which basket is the best. For every possible basket, how many of the recipes could you cook?</p>
<p>There are about a million baskets. A recipe fits if everything it needs is in the basket. So for each basket you would look at all smaller ones inside it, and that makes three and a half billion looks.</p>
<p>It can be done with twenty-one million. You go over all baskets twenty times, once for each ingredient, and each time you make one small addition.</p>
<p>The same question comes up wherever things are put together from a few parts. Which rights does a user need? Which groups of guests can share a table? How many words can you lay with these letters?</p>
<p>I like it because you never look at a basket inside a basket, and still nobody is forgotten.</p>

<h3 id="sums-over-subsets">Eggs and Flour</h3>
<p>Begin with two ingredients, eggs and flour. In the book there is $1$ recipe that needs neither, $2$ need only eggs, $3$ only flour, and $4$ need both. How many can you cook with each basket?</p>
<p>Go over all baskets once for the eggs. Every basket <em>with</em> eggs takes over what the same basket <em>without</em> eggs has. Then do it once more for the flour:</p>
<table class="steps">
<thead><tr><th>basket</th><th>at first</th><th>after eggs</th><th>after flour</th></tr></thead>
<tbody>
<tr><td>empty</td><td>1</td><td>1</td><td class="result">1</td></tr>
<tr><td>eggs</td><td>2</td><td>2 + 1 = 3</td><td class="result">3</td></tr>
<tr><td>flour</td><td>3</td><td>3</td><td class="result">3 + 1 = 4</td></tr>
<tr><td>both</td><td>4</td><td>4 + 3 = 7</td><td class="result">7 + 3 = 10</td></tr>
</tbody>
</table>
<p>With both you can cook $1 + 2 + 3 + 4 = 10$, all of them. And you made only four additions.</p>
<p><b>Why is nothing counted twice?</b> Take the recipe that needs neither. It comes to the basket with both on exactly one way, first by the eggs and then by the flour. The other way round isn't possible, because the eggs always come first.</p>
<img src="img/lattice.svg" alt="the eight baskets that can be made from a, b and c, in rows by size; blue arrows for the round of a, red for b, green for c, each from a basket to the same one with one thing more"/>
<p>With three ingredients there are three rounds, one for each colour. From any basket to any larger one there is exactly one way that goes first blue, then red, then green.</p>

<h3 id="going-back">Going Back</h3>
<p>Now the other way. Somebody tells you how many recipes you can cook with each basket, $1, 3, 4, 10$. How many need <em>exactly</em> both?</p>
<p>Do the same rounds and subtract where you added. After the eggs you have $1, 2, 4, 6$, and after the flour $1, 2, 3, 4$. There they are.</p>
<p>In one line it is $10 - 3 - 4 + 1 = 4$. You take away those that need no flour and those that need no eggs. The one that needs neither was taken away twice, so add it again. This is known as <a href="../inclusion-exclusion/index.html">inclusion and exclusion</a>.</p>

<h3 id="fast-subset-convolution">Two Who Share a Basket</h3>
<p>A harder question. Ann and Ben divide a basket between them. Every ingredient goes to exactly one of the two. Ann can do $f$ things with her part, and Ben $g$ things with his. In how many ways can they do something, over all ways of dividing it?</p>
<p>The trick is the size. Suppose that Ann's part and Ben's part together make the whole basket. If the basket has $6$ things and their parts have $3$ and $4$, then one thing was counted twice, and they overlap. <b>If the sizes add up exactly, there is no overlap.</b></p>
<p>So sort everything by size first. Do the rounds from above for each size alone. Then multiply, but only sizes that add up to the size of the basket. In the end go back. That takes a few seconds for eighteen things, where dividing every basket by hand would take much longer.</p>

<h3 id="guests-at-tables">Guests Who Quarrel</h3>
<p>Ten guests are coming, and some of them can't stand each other. How many tables do you need, so that nobody sits with an enemy?</p>
<p>Write down for each group of guests whether it can share a table, $1$ for yes and $0$ for no. Then divide the whole party into two such groups, as Ann and Ben divided the basket, then into three, and so on. As soon as you get something other than $0$, you have enough tables. You also know in how many ways it can be done.</p>
<p>The demo does this for ten guests with fifteen quarrels, a famous picture called the Petersen graph. Two tables aren't enough, but three are.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Think of it when something is made of up to twenty parts:</p>
<ul>
<li><b>Rights.</b> A user has a set of rights. Which programs may he start? That is the question with the basket.</li>
<li><b>Which numbers share a bit?</b> Write each number in bits. The bits that are $1$ are the ingredients.</li>
<li><b>Teams.</b> Divide twenty people into teams, and each team has a value. What is the best division?</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Only for few things.</b> With every new ingredient there are twice as many baskets. Up to about twenty-five it works. With forty there are a million million, and nothing helps.</p>
<p><b>One loop inside the other, in the right order.</b> The ingredients must be outside and the baskets inside. If you swap the two loops, things are counted twice. It is the most common mistake.</p>
<p><b>The numbers get large.</b> Calculate on a clock with a large prime number of hours, if you only need to know whether something is zero, or take a type for large numbers.</p>
<p><b>Looking for the largest and not for the sum?</b> The rounds work as well. But you can't go back, because from the largest you can't take anything away.</p>
<p>In books going forward is the zeta transform, and going back is the Möbius transform. The sharing is the subset convolution. Andreas Björklund and three colleagues made it fast in 2007. For numbers in a row and not for baskets, the <a href="../fft/index.html">Fourier transform</a> plays the same part.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a basket is a number, bit i says if i is in it
forward(f) {                 # sum over all inside
  for each ingredient i:
    for each basket S with i:
      f[S] <- f[S] + f[S without i]
}

back(f) {
  the same with - where + was
}

shared(f, g) {               # each thing to one
  for each size k {
    F[k] <- forward(f, only baskets of size k)
    G[k] <- forward(g, only baskets of size k)
  }
  for each size k {
    H <- back(sum of F[i] * G[k - i] over i)
    h[S] <- H[S] for the baskets S of size k
  }
  return h
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair is a quarrel between two guests. The page says for every number of tables in how many ways the guests can sit down in peace. Take away a few quarrels and see how the numbers grow.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function scRandom() {
    const n = 9, out = new Set();
    for (let i = 0; i < 16; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('scedges').value = [...out].join(', ');
    scRun();
}
function scRun() {
    const { names, E } = gdParse(document.getElementById('scedges').value, false), out = document.getElementById('scout'), n = names.length;
    if (n > 14) { out.textContent = 'Take at most 14 guests.'; return; }
    if (E.some(([u, v]) => u === v)) { out.textContent = 'Somebody quarrels with himself, so he can sit nowhere.'; return; }
    const t0 = performance.now(), counts = independentPartitions(n, E), ms = performance.now() - t0, chi = counts.findIndex((c, j) => j > 0 && c > 0);
    // a colouring with chi colours, found greedily over the independent sets for the picture: the counts are exact, the colouring is one example
    const colour = new Array(n).fill(-1), adj = names.map(() => new Set());
    E.forEach(([u, v]) => { adj[u].add(v); adj[v].add(u); });
    const tryColour = (v, k) => { if (v === n) return true; for (let c = 0; c < k; c++) if (![...adj[v]].some(u => colour[u] === c)) { colour[v] = c; if (tryColour(v + 1, k)) return true; } colour[v] = -1; return false; };
    if (chi > 0) tryColour(0, chi);
    const fills = ['rgba(0,0,255,0.3)', 'rgba(255,0,0,0.3)', 'rgba(0,128,0,0.35)', 'rgba(255,140,0,0.35)', 'rgba(128,0,128,0.3)', 'rgba(0,128,128,0.35)', 'rgba(165,42,42,0.3)', 'rgba(128,128,128,0.35)'];   // translucent, so labels stay readable in every theme
    out.innerHTML = gdDraw(names, E, { edgeColor: () => 'gray', nodeFill: v => colour[v] >= 0 ? fills[colour[v] % fills.length] : 'white' }) +
        '<p>' + counts.map((c, j) => j ? j + (j === 1 ? ' set: ' : ' sets: ') + c : '').filter(Boolean).join('; ') + ' (mod ' + P + '). ' +
        (chi > 0 ? 'Chromatic number ' + chi + '; the colours show one such split.' : '') + ' ' + ms.toFixed(1) + ' ms.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="scedges" rows="3" cols="60">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea><br/>
  <button onClick="scRun()">Count</button>
  <button onClick="scRandom()">Other quarrels</button>
  <div id="scout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1250790.1250801">Fourier Meets Möbius: Fast Subset Convolution</a> - Björklund, Husfeldt, Kaski and Koivisto (2007).</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/070683933">Set Partitioning via Inclusion-Exclusion</a> - Björklund, Husfeldt and Koivisto (2009), chromatic number in $O^*(2^n)$.</li>',
]
page('subset-convolution/index.html', 'Subset Transforms and Fast Subset Convolution', body, 'cores/subset-convolution.js', demo_js, demo_html, 'scRun();', further)
