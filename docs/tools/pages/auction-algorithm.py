import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>At an auction nobody plans what is best for everyone. Each person just
goes after the best deal they can see. Yet if the bidding follows one
simple rule, the result is the best plan there is.</p>
<p>Bertsekas' auction algorithm solves the assignment
problem: $n$ people, $n$ objects, a benefit $a_{ij}$ for giving object $j$
to person $i$, and the task of choosing a one-to-one assignment with the
largest total benefit. <a href="../hungarian/index.html">Hungarian Algorithm</a> solves it with potentials and augmenting paths in
$O(n^3)$. The auction gets there by letting people bid: objects carry
prices, everyone wants the object with the best benefit minus price, and
outbid people bid again. It is simple, it parallelises naturally (all
unassigned people can bid at once), and with scaling it is often faster
than the Hungarian method on large sparse problems. Bertsekas introduced
it in 1979 and published the full method in 1988; it is used in tracking (assigning radar returns to targets),
in transport and in large-scale assignment solvers. I like it because a
market with an ever so slightly rising price turns out to be an exact
optimisation algorithm.</p>

<h3 id="bidding">Bidding</h3>
<p>Every object $j$ has a price $p_j$, starting at $0$. An unassigned
person $i$ finds the object with the best <em>value</em> $a_{ij} - p_j$, and
also the second-best value. They bid for the best object, raising its
price by the gap between the two values plus a small $\varepsilon$: just
enough that the object would still be their best choice, by a margin
$\varepsilon$. The object goes to them, and its previous owner, if any,
becomes unassigned and will bid again. Prices only rise, by at least
$\varepsilon$ per bid, so the auction ends.</p>
<p>Take two people and two flats, and leave the tiny step out of the
numbers. The flats are worth $10$ and $8$ to A, and $9$ and $5$ to B. A
goes for the first flat, which is $2$ better, and its price rises to $2$.
For B it is still the better deal, $7$ against $5$, so B bids it up to
$4$. Now it is worth only $6$ to A, who takes the second one for $8$. The
total is $8 + 9 = 17$, where the other way round gives $15$.</p>
<img src="img/auction.svg" alt="a 4 by 4 benefit matrix for bidders A to D with the optimal assignment boxed in blue, total 30, final prices under each object, and the list of nine bids in order, including bidders being outbid and bidding again" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="why-it-is-optimal">Why It Is Optimal</h3>
<p>When the auction stops, every person holds an object whose value is
within $\varepsilon$ of the best value available to them; this is
<em>$\varepsilon$-complementary slackness</em>. Summing over everyone, the
total benefit is within $n\varepsilon$ of the best possible, by linear
programming duality with the prices as the dual variables. With integer
benefits, multiply them all by $n + 1$ and use $\varepsilon = 1$: then
being within $n$ of the optimum, on a scale where different assignments
differ by multiples of $n + 1$, means being exactly optimal. One round
with a tiny $\varepsilon$ can take many bids, since prices creep up slowly
when several people want the same objects; <em>$\varepsilon$-scaling</em>
starts with a large $\varepsilon$ and divides it in rounds, reusing the
prices, which gives the good running times. The tests compare the result
with every assignment on $1500$ random matrices up to $7 \times 7$ and
check the slackness condition at the end.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>auction(a) {                         # benefits scaled by n + 1, eps = 1
  prices p <- 0; everyone unassigned
  while someone i is unassigned {
    j <- the object maximising a[i][j] - p[j]; v1 <- that value; v2 <- the second best
    p[j] <- p[j] + (v1 - v2) + eps
    give j to i; its previous owner becomes unassigned
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through an auction on a random benefit matrix (benefits shown
unscaled). Each step is one bid: the bidder, the object, how far its
price rose, and who was pushed out. The last step compares the result
with the best of all $n!$ assignments, for sizes up to $8$.</p>
'''
demo_js = ESC + r'''

const AU_CODE = ['an unassigned person bids for its best object', 'the price rises by the gap to the second best + eps', 'the previous owner is out and will bid again', 'everyone is assigned: optimal'];
let auPlayer = null, auA = [];
function auDraw(f) {
    const n = auA.length, C = Math.min(44, Math.floor(300 / n));
    let svg = '<svg viewBox="0 0 480 ' + (n * C + 50) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the benefit matrix, assignment and prices">';
    for (let i = 0; i < n; i++) {
        svg += '<text x="16" y="' + (20 + i * C + C / 2 + 4) + '" font-size="12">' + String.fromCharCode(65 + i) + '</text>';
        for (let j = 0; j < n; j++) {
            const own = f.obj[i] === j, hot = f.i === i && f.j === j;
            svg += '<rect x="' + (30 + j * C) + '" y="' + (20 + i * C) + '" width="' + C + '" height="' + C + '" fill="' + (own ? '#dde6ff' : 'none') + '" stroke="' + (hot ? 'red' : own ? 'blue' : '#999999') + '" stroke-width="' + (hot ? 2.5 : own ? 2 : 0.6) + '"/><text x="' + (30 + j * C + C / 2) + '" y="' + (20 + i * C + C / 2 + 4) + '" text-anchor="middle" font-size="' + Math.min(13, C / 2.5) + '">' + auA[i][j] + '</text>';
        }
    }
    for (let j = 0; j < n; j++) svg += '<text x="' + (30 + j * C + C / 2) + '" y="' + (20 + n * C + 16) + '" text-anchor="middle" font-size="9" fill="red">' + f.price[j] + '</text>';
    svg += '<g transform="translate(' + (40 + n * C) + ',' + (20 + n * C + 16) + ')">' + /*text 10 gray start prices (scaled)*/'' + '</g>';
    return svg + '</svg>';
}
function auRun() {
    const n = +document.getElementById('aun').value;
    auA = Array.from({ length: n }, () => Array.from({ length: n }, () => Math.floor(Math.random() * 20)));
    const N = (i) => String.fromCharCode(65 + i), frames = [{ line: 0, obj: new Array(n).fill(-1), price: new Array(n).fill(0), i: -1, j: -1, note: n + ' people, ' + n + ' objects; prices start at 0' }];
    const res = auction(auA, b => frames.push({ line: b.old >= 0 ? 2 : 1, obj: b.obj, price: b.price, i: b.i, j: b.j, note: N(b.i) + ' bids for object ' + (b.j + 1) + ', raising its price by ' + b.inc + (b.old >= 0 ? '; ' + N(b.old) + ' is out' : '') }));
    const best = n <= 8 ? bestAssignmentBrute(auA) : null;
    frames.push({ ...frames[frames.length - 1], line: 3, i: -1, j: -1, note: 'total benefit ' + res.total + ' after ' + res.bids + ' bids' + (best !== null ? '; the best of all ' + n + '! assignments is ' + best : '') });
    if (!auPlayer) auPlayer = new Player(document.getElementById('auplayer'), { code: AU_CODE, frames: [], draw: auDraw });
    auPlayer.load(frames);
    auPlayer.go(1e9);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>size <select id="aun" onchange="auRun()"><option>3</option><option selected>5</option><option>7</option><option>10</option></select></label>
  <button onClick="auRun()">New benefits</button>
  <div id="auplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02186476">The Auction Algorithm: A Distributed Relaxation Method for the Assignment Problem</a> - Bertsekas (1988).</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/inte.20.4.133">The Auction Algorithm for Assignment and Other Network Flow Problems: A Tutorial</a> - Bertsekas (1990).</li>',
]
page('auction-algorithm/index.html', "Bertsekas' Auction Algorithm", body, 'cores/auction-algorithm.js', demo_js, demo_html, 'auRun();', further)
