import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Who is important in a village? Somebody to whom important people listen. That sounds like a circle. To know who is important, you must already know who is important.</p>
<p>But you can work it out, and quite easily. Let somebody wander through the web. On every page he clicks on a random link, and then again, for ever. Where he spends most of his time, there it is important.</p>
<p>Two students, Larry Page and Sergey Brin, tried this in 1998 with $24$ million pages. The results were so much better than everything before that they founded a company, Google.</p>
<p>Today search engines look at hundreds of things. But the idea is used everywhere else. Which paper has changed a field? Which gene matters? Whom should you follow? What else could you like?</p>
<p>I like it because it answers a question that goes round in circles by going round in circles.</p>

<h3 id="the-random-surfer">Three Pages</h3>
<p>There are three pages. $A$ links to $B$ and to $C$. $B$ links to $C$. $C$ links to $A$. In the beginning a third of all readers are on each page. Now everybody clicks once, then once more, and so on:</p>
<table class="steps">
<thead><tr><th>clicks</th><th>A</th><th>B</th><th>C</th></tr></thead>
<tbody>
<tr><td>0</td><td>0.33</td><td>0.33</td><td>0.33</td></tr>
<tr><td>1</td><td>0.33</td><td>0.17</td><td>0.50</td></tr>
<tr><td>2</td><td>0.50</td><td>0.17</td><td>0.33</td></tr>
<tr><td>3</td><td>0.33</td><td>0.25</td><td>0.42</td></tr>
<tr><td>10</td><td>0.41</td><td>0.20</td><td>0.40</td></tr>
<tr><td>in the end</td><td class="result">0.40</td><td class="result">0.20</td><td class="result">0.40</td></tr>
</tbody>
</table>
<p>Look at the first click. The readers on $A$ divide, half to $B$ and half to $C$. All readers on $B$ go to $C$. All on $C$ go to $A$. So $C$ gets $0.17 + 0.33 = 0.50$.</p>
<p><b>After a while nothing changes any more.</b> Check it. $A$ gives $0.2$ to $B$ and $0.2$ to $C$. $B$ passes its $0.2$ on to $C$, which then has $0.4$. And $C$ gives its $0.4$ to $A$. Everybody has what he had before.</p>
<p>These numbers are the rank. $A$ has only one link to it, but it comes from $C$, and $C$ is important. $B$ has only half of the attention of $A$.</p>

<h3 id="the-bored-reader">The Bored Reader</h3>
<p>Two things can go wrong.</p>
<p><b>A dead end.</b> Some pages have no links at all. A reader who comes there would never get away.</p>
<p><b>A trap.</b> Two pages that link only to each other catch everybody who comes near. In the end they have all the readers.</p>
<p>So give him a bit of boredom. Out of $100$ clicks, $85$ follow a link. In the other $15$ he closes the page and types a random address. From a dead end he always does that. Then nobody is ever stuck, and every page gets at least a small visit.</p>
<img src="img/ranks.svg" alt="eight pages as circles whose size shows their rank; C with four links to it has 0.22, F with only one link, from C, has 0.20, B with two links from small pages has 0.11, and G without any link to it has 0.02"/>
<p>Look at $F$. It has a single link, but from $C$. So it is nearly as large as $C$ and much larger than $B$, which has two. <b>It counts who links to you, and not only how many.</b></p>

<h3 id="power-iteration">How Many Clicks?</h3>
<p>You don't have to follow one reader for years. Take shares, as in the table, and let all of them click at once. For each click you go through all links one time.</p>
<p><b>The boredom also makes it fast.</b> At each click a part of the readers is spread out evenly, and so the beginning is soon forgotten. The error gets at least $15\%$ smaller each time. After $50$ clicks the order is good enough, and after $170$ you have twelve correct digits. <b>That doesn't depend on how large the web is.</b></p>

<h3 id="personalised-pagerank">What Could I Like?</h3>
<p>Change one thing. When the reader gets bored, he doesn't go to a random page. He always goes back to the one <em>you</em> like. Then he spends his time around it, and the rank says how close each page is to yours.</p>
<p>It is better than counting steps. A page that you reach in many ways gets more than one that you reach in only one way. In a shop this gives you "people who bought this also bought". In a social network it tells you whom you may know.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>People cheat.</b> Somebody makes a thousand empty pages that all link to his own. Each of them has a little rank from the bored readers, and together that adds up. Search engines have fought against this for twenty-five years.</p>
<p><b>Old pages win.</b> A new page has no links yet, however good it is. For news you need something else.</p>
<p><b>A link isn't always praise.</b> "Never buy there" is a link, too.</p>
<p><b>Links divide the rank.</b> If a page has a hundred links, each gets a hundredth. So a link from a small page with only one link can be worth more than one from a large page with thousands.</p>
<p><b>If there is no direction</b>, as between friends, the rank is nearly the same as the number of friends. Then just count.</p>
<p>In books the shares are called a stationary distribution, and to click again and again is power iteration. With $d = 0.85$ and $n$ pages, the rank of page $j$ is
$$r_j = \frac{1 - d}{n} + d \sum_{i \to j} \frac{r_i}{\text{links of } i}.$$</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>rank(pages, links) {
  n <- how many pages there are
  r[p] <- 1 / n for every page p
  repeat 50 times {
    new[p] <- 0.15 / n for every page p
    for each page p {
      if p has links:
        for each link p -> q:
          new[q] <- new[q]
                    + 0.85 * r[p] / links of p
      else:
        spread 0.85 * r[p] evenly over all pages
    }
    r <- new
  }
  return r
}

# close to one page: the bored readers
# (the 0.15) all go back to that page
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here is a small web. Let everybody begin on a random page, and then click step by step. The larger a circle, the more readers are there. Click on a page, and the bored readers always go back to it.</p>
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
    document.getElementById('prnote').textContent = (prSrc < 0 ? 'After ' : 'Bored readers go back to ' + String.fromCharCode(65 + prSrc) + '. After ') + prIt + (prIt === 1 ? ' click' : ' clicks') + ' the most readers are on ' + top.map(([v, i]) => String.fromCharCode(65 + i) + ' ' + v.toFixed(3)).join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="prNew()">New web</button> <button onClick="prReset()">Begin again</button> <button onClick="prStep(1)">One click</button> <button onClick="prStep(50)">50 clicks</button>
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
