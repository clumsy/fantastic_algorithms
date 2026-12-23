import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Who is important? Someone whom important people listen to. That sounds like a
circle, but you can calculate it. Let somebody wander from page to page, always
following a random link. Where he is most often, there it is important.</p>
<p>This post describes PageRank, Sergey Brin and Larry Page's 1998 measure of a web page's importance: the share of time a random
surfer spends on it, who keeps following a random link and now and then jumps to a random page. A page ranks high when pages that
rank high link to it, which is exactly an eigenvector equation, solved by letting the surfer walk.</p>
<p>The same
idea ranks scientific papers by citations, people in social networks, genes in interaction networks and the importance of
functions in a call graph, and its personalised form recommends whatever is close to what someone already likes.</p>
<p>I like it because
a definition that refers to itself turns into a fixed point that simple repetition finds.</p>

<h3 id="the-random-surfer">The Random Surfer</h3>
<p>Let a page with $k$ outgoing links pass $1/k$ of its rank along each. With probability $d = 0.85$ the surfer follows a link, and
otherwise it jumps to a page chosen uniformly, so
$$r_j = \frac{1 - d}{n} + d \sum_{i \to j} \frac{r_i}{\text{out}(i)}.$$
Leave out the jumps for a moment and take three pages: $A$ links to $B$ and $C$, $B$ links to $C$, and $C$ links to $A$.
The ranks are $0.4$, $0.2$ and $0.4$. $A$ gives $0.2$ to each of its two, $B$ passes its $0.2$ on to $C$, and $C$ gives its
$0.4$ back to $A$. Everyone gets what they had.</p>
<p>
A page with no outgoing links, a <em>dangling</em> page, would leak rank; the surfer there jumps anywhere, so its rank is spread over
all pages. The ranks are the stationary distribution of this Markov chain, and they add up to $1$:</p>
<img src="img/ranks.svg" alt="eight pages drawn as circles whose areas show their PageRank; C, linked from four pages, has 0.22; F, linked only from C, has 0.20; B, linked from A and D, has 0.11; G, with no incoming links, has 0.02" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The jump is what makes the chain well behaved. Without it, a group of pages that links only among itself would trap the surfer and
absorb all the rank, and pages no link reaches would get none; with it, every page is reachable from every other in one step, the
chain has a unique stationary distribution, and every page gets at least $(1 - d)/n$.</p>

<h3 id="power-iteration">Power Iteration</h3>
<p>Start with every page at $1/n$ and apply one step of the surfer to the whole distribution, over and over. Each step costs one pass over
the links, and the error shrinks at least by a factor $d$ per step, because the jump mixes a fraction $1 - d$ of the mass perfectly every
time.</p>
<p>That bound does not depend on the size of the web: about $170$ steps reach an error of $10^{-12}$, and the original crawl of $322$
million links needed about $50$ to rank pages usefully. On random graphs the walk mixes faster still; the demo's tests needed $33$ steps on
$2{,}000$ random pages and found the worst case $0.85$ per step on two communities joined by one link. The results matched the exact
solution of the linear system $(I - d M)\,r = (1 - d)/n$ on $200$ small graphs, and a simulated surfer's visit counts.</p>

<h3 id="personalised-pagerank">Personalised PageRank</h3>
<p>If the surfer always jumps back to one page, or a set of pages, instead of to a uniform page, the stationary distribution ranks pages by
how easily the walk reaches them from there: a notion of proximity that accounts for all paths, not only the shortest. Twitter's "who to
follow" and many recommendation and graph-learning methods use it, and it can be approximated locally, touching only pages near the
source. Ranks can also be gamed, by link farms that point many pages at one; much of the history of search ranking after 1998 is about
discounting such links.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>pagerank(graph, d = 0.85) {
  r <- 1/n for every page
  repeat until the change is tiny {
    next <- (1 - d)/n for every page
    for each page i with links: for each link i -> j: next[j] += d * r[i] / out(i)
    spread d * (rank of dangling pages) evenly over all pages
    r <- next
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A random web of pages; each circle's area shows its rank. Step the power iteration from the uniform start, or click a page to
personalise the ranks to it.</p>
'''
demo_js = ESC + r'''

let prG = null, prR = null, prIt = 0, prSrc = -1;
function prNew() {
    const n = 14, pos = Array.from({ length: n }, () => [40 + Math.random() * 400, 30 + Math.random() * 260]), E = [];
    for (let i = 0; i < n; i++) { const k = Math.floor(Math.random() * 3); for (let t = 0; t < k; t++) { let j = Math.floor(Math.random() * n); if (j !== i && !E.some(e => e[0] === i && e[1] === j)) E.push([i, j]); } }
    prG = { n, pos, E }; prSrc = -1; prReset();
}
function prReset() { prR = new Array(prG.n).fill(1 / prG.n); prIt = 0; prDraw(); }
function prStep(k) { const v = prSrc < 0 ? new Array(prG.n).fill(1 / prG.n) : prG.pos.map((_, i) => i === prSrc ? 1 : 0), out = outLinks(prG.n, prG.E); for (let t = 0; t < k; t++) { prR = surferStep(out, prR, 0.85, v); prIt++; } prDraw(); }
function prPick(i) { prSrc = prSrc === i ? -1 : i; prReset(); prStep(100); }
function prDraw() {
    const { n, pos, E } = prG, rad = i => 5 + 70 * Math.sqrt(prR[i] / Math.PI);
    let svg = '<svg viewBox="0 0 480 320" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a web of pages sized by rank"><defs><marker id="prar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    E.forEach(([a, b]) => { const [x1, y1] = pos[a], [x2, y2] = pos[b], L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L; svg += '<line x1="' + (x1 + ux * rad(a)).toFixed(1) + '" y1="' + (y1 + uy * rad(a)).toFixed(1) + '" x2="' + (x2 - ux * (rad(b) + 2)).toFixed(1) + '" y2="' + (y2 - uy * (rad(b) + 2)).toFixed(1) + '" stroke="gray" marker-end="url(#prar)"/>'; });
    pos.forEach(([x, y], i) => svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + rad(i).toFixed(1) + '" fill="' + (i === prSrc ? '#ffe0c0' : '#e8eeff') + '" stroke="' + (i === prSrc ? 'darkorange' : '#2962ff') + '" style="cursor: pointer;" onclick="prPick(' + i + ')"/><text x="' + x.toFixed(1) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="middle" font-size="11" fill="#2962ff" pointer-events="none">' + String.fromCharCode(65 + i) + '</text>');
    document.getElementById('prfig').innerHTML = svg + '</svg>';
    const top = prR.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]).slice(0, 3);
    document.getElementById('prnote').textContent = (prSrc < 0 ? 'PageRank' : 'Personalised to ' + String.fromCharCode(65 + prSrc)) + ' after ' + prIt + (prIt === 1 ? ' step' : ' steps') + '. Highest: ' + top.map(([v, i]) => String.fromCharCode(65 + i) + ' ' + v.toFixed(3)).join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="prNew()">New web</button> <button onClick="prReset()">Uniform start</button> <button onClick="prStep(1)">One step</button> <button onClick="prStep(50)">50 steps</button>
  <div id="prfig"></div>
  <p id="prnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0169-7552(98)00110-X">The Anatomy of a Large-Scale Hypertextual Web Search Engine</a> - Brin and Page (1998), Computer Networks and ISDN Systems.</li>',
 '<li>The PageRank Citation Ranking: Bringing Order to the Web - Page, Brin, Motwani and Winograd (1999), Stanford technical report.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/15427951.2004.10129091">Deeper Inside PageRank</a> - Langville and Meyer (2004), Internet Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/2488388.2488433">WTF: The Who to Follow Service at Twitter</a> - Gupta, Goel, Lin, Sharma, Wang and Zadeh (2013), WWW.</li>',
]
page('pagerank/index.html', 'PageRank', body, 'cores/pagerank.js', demo_js, demo_html, 'prNew(); prStep(50);', further)
