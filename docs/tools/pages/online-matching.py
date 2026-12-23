import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Guests arrive at a small hotel one at a time, and each likes only some
of the rooms. Every guest wants a key on the spot, and nobody can be moved
later. Give the first one the wrong room, and the next may have to be sent
away.</p>
<p>This is online bipartite matching, and the Ranking algorithm is the
best way to play it. One side of a bipartite graph, say ad slots, is known in
advance; the other side, users, arrives one vertex at a time with its
edges, and each arrival must be matched to a free neighbour immediately
and irrevocably, or left unmatched.</p>
<p>No algorithm can see the future, so
the measure is the <em>competitive ratio</em>: the worst case, over all
graphs and arrival orders, of the expected matching size divided by the
maximum matching. Greedy, matching each arrival to any free neighbour,
achieves $1/2$, and a bad choice of neighbour keeps it there.</p>
<p>Karp, Umesh
Vazirani and Vijay Vazirani showed in 1990 that one random decision made
up front, a random order of the known side, raises it to $1 - 1/e \approx 0.632$,
and that no online algorithm can do better.</p>
<p>Online advertising (the
AdWords problem), ride-hailing and kidney exchange all face versions of
it.</p>
<p>I like it because choosing a random order once, before anything
happens, beats any clever decisions made along the way.</p>

<h3 id="greedy-gets-half">Greedy Gets Half</h3>
<p>Greedy never leaves an arriving vertex unmatched while it has a free
neighbour, so its matching is <em>maximal</em>: every edge of a maximum
matching touches a greedy edge, and a greedy edge touches at most two of
them, so greedy has at least half as many edges. The bound is tight. Take
$n$ users and $n$ slots where user $i$ may take slots $i$ to $n - 1$: user $i$
taking slot $i$ matches everyone, but a greedy that takes the
<em>last</em> free slot gives the first half of the users the slots the
second half needed, and matches only $n/2$.</p>

<h3 id="ranking">Ranking</h3>
<p>Start with two slots. The first user can take either, the second only
one of them. Whatever fixed rule you follow, there is a case in which the
first user gets the very slot that the second one needs, and only one of
the two is served. Toss a coin, and you are right half of the time:
$1.5$ users on average.</p>
<p>Ranking draws a uniformly random permutation of the slots before any
user arrives, and matches each arrival to its free neighbour that comes
first in that permutation. The analysis (later simplified by Birnbaum
and Mathieu, and others) shows that each edge of a maximum matching is
"covered" with probability at least $1 - 1/e$ when the random order is
averaged over, so the expected matching has at least $(1 - 1/e)$ times as
many edges as the maximum. On the triangle above with $400$ users and
slots, the last-free-slot greedy matched exactly half, and Ranking averaged
$0.632$ of the maximum over $200$ random orders, so the bound is tight for
Ranking. The same triangle, with its slots relabelled at random, is also
the instance behind the lower bound: against it, no online algorithm,
randomised or not, does better than $1 - 1/e$ in expectation.</p>
<img src="img/triangle.svg" alt="the upper-triangle instance with eight users and eight slots, user i may take slots i to 7; on the left a greedy that takes the last free slot matches 4, on the right Ranking with one random order of the slots matches 5" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>ranking(slots) {
  order <- a uniformly random permutation of the slots        # once, before anything arrives
  when a user u arrives with neighbours N(u):
    v <- the free slot in N(u) that comes first in order
    if v exists: match u with v, for good
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Run Ranking many times on the triangle instance, or on a random
bipartite graph, and see the average fraction of the maximum matching it
achieves, against greedy with the worst choices.</p>
'''
demo_js = ESC + r'''

function rkRun() {
    const kind = document.getElementById('rkk').value, n = +document.getElementById('rkn').value, trials = 300;
    const arr = kind === 'triangle' ? triangleInstance(n) : Array.from({ length: n }, () => [...Array(n).keys()].filter(() => Math.random() < 3 / n));
    const M = maxBipartite(n, arr), bad = greedyOnline(n, arr, f => f[f.length - 1]);
    const sizes = []; for (let k = 0; k < trials; k++) sizes.push(ranking(n, arr).size);
    const avg = sizes.reduce((a, b) => a + b, 0) / trials, lo = Math.min(...sizes), hi = Math.max(...sizes);
    // a histogram of Ranking's sizes as a fraction of the maximum
    const bins = 20, cnt = new Array(bins).fill(0); sizes.forEach(s => cnt[Math.min(bins - 1, Math.floor(s / Math.max(1, M) * bins))]++);
    const top = Math.max(...cnt), X = f => 30 + f * 420;
    let svg = '<svg viewBox="0 0 480 160" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the distribution of Ranking\'s matching sizes">';
    cnt.forEach((c, b) => svg += '<rect x="' + X(b / bins) + '" y="' + (130 - 110 * c / top) + '" width="' + (420 / bins - 2) + '" height="' + (110 * c / top) + '" fill="#dde6ff" stroke="blue"/>');
    [[bad / Math.max(1, M), 'red', 'greedy', 20], [1 - 1 / Math.E, 'gray', '1 - 1/e', 34]].forEach(([f, c, l, y]) => svg += '<line x1="' + X(f) + '" y1="10" x2="' + X(f) + '" y2="130" stroke="' + c + '" stroke-dasharray="4,3"/><text x="' + (X(f) - 3) + '" y="' + y + '" text-anchor="end" font-size="11" fill="' + c + '">' + l + '</text>');
    [0, 0.5, 1].forEach(f => svg += '<text x="' + X(f) + '" y="146" text-anchor="middle" font-size="10" fill="gray">' + f + '</text>');
    document.getElementById('rkfig').innerHTML = svg + '</svg>';
    document.getElementById('rknote').textContent = 'maximum matching ' + M + '; worst-choice greedy ' + bad + ' (' + (bad / Math.max(1, M)).toFixed(3) + '); Ranking over ' + trials + ' random orders: average ' + avg.toFixed(1) + ' (' + (avg / Math.max(1, M)).toFixed(3) + '), from ' + lo + ' to ' + hi + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>graph <select id="rkk" onchange="rkRun()"><option value="triangle" selected>upper triangle</option><option value="random">random, about 3 edges each</option></select></label>
  <label>n <select id="rkn" onchange="rkRun()"><option>20</option><option selected>100</option><option>400</option></select></label>
  <button onClick="rkRun()">Run again</button>
  <div id="rkfig"></div>
  <p id="rknote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/100216.100262">An Optimal Algorithm for On-line Bipartite Matching</a> - Karp, Vazirani and Vazirani (1990).</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - the offline maximum matching it is compared with.</li>',
]
page('online-matching/index.html', 'Online Bipartite Matching by Ranking', body, 'cores/online-matching.js', demo_js, demo_html, 'rkRun();', further)
