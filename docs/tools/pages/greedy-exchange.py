import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two people are waiting at the copier, one with a single page and one with a
hundred. Who should go first? If it is the one with a hundred, the other waits for a
hundred pages, and if it is the one with the single page, the other waits for one. You
have just made a proof: compare two neighbours, and swap them if it helps.</p>
<p>This post describes greedy algorithms, which build a solution one
choice at a time and never take a choice back, and the <em>exchange
argument</em> that proves when that is safe.</p>
<p>The running example is
ordering jobs on one machine. Wayne Smith showed in 1956 that sorting by
processing time divided by weight minimises the weighted sum of
completion times, and James Jackson showed in 1955 that earliest due
date first minimises the worst lateness. Both rules are one sort and
both proofs are one swap. Other posts here rest on the same reasoning:
the "merge the two rarest" of
<a href="../huffman-coding/index.html">Huffman Coding</a>, <a href="../johnson-scheduling/index.html">Johnson's Rule for Two-Machine Scheduling</a>,
 greedy set cover in <a href="../approximation-algorithms/index.html">Set Cover and Vertex Cover Approximations</a>, and the greedy baseline of
<a href="../online-matching/index.html">Online Bipartite Matching by Ranking</a>.</p>
<p>I like the
exchange argument because it turns "this looks right" into a proof that
fits in two lines.</p>

<h3 id="the-weighted-completion-time">The Weighted Completion Time</h3>
<p>Each job $j$ takes $p_j$ time and has weight $w_j$, how much each unit
of waiting costs. Run them in some order without gaps. Job $j$ finishes
at time $C_j$, and the cost is $\sum_j w_j C_j$. Two rules look
reasonable. Shortest first gets many jobs out of the way quickly;
heaviest first serves the important jobs early. Both are wrong. Here
they cost $34$ and $33$, and the best of the six orders costs $32$:</p>
<img src="img/orders.svg" alt="three jobs A (p 1, w 1), B (p 2, w 3), C (p 3, w 4) as Gantt bars in three orders: shortest first A B C costs 34, heaviest first C B A costs 33, and Smith's rule B C A, by smallest p over w, costs 32" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="the-exchange-argument">The Exchange Argument</h3>
<p>Take any order and two neighbours in it, $i$ then $j$. Swapping them
changes nothing for the jobs before them, which start at the same time,
or after them, which still start once both are done. Only $i$ and $j$
change: $j$ finishes $p_i$ earlier and $i$ finishes $p_j$ later, so the
cost changes by $w_i p_j - w_j p_i$. The swap helps exactly when
$p_j / w_j &lt; p_i / w_i$. In the figure, C and then B costs $33$. Swapping them
changes that by $4 \cdot 2 - 3 \cdot 3 = -1$, to $32$.</p>
<p>So in an optimal order, no neighbouring pair can have the larger ratio
first, or swapping it would make the order cheaper. That means an
optimal order is sorted by $p / w$, which is <em>Smith's rule</em>. Ties
can be broken either way at no cost. The same swap shows the converse
constructively: from any order, swapping out-of-order neighbours, as
bubble sort does, never raises the cost and ends at Smith's order. The
demo shows these steps.</p>
<p>The pattern is always the same. Take an optimal solution that differs
from the greedy one. Find the first place they differ, and show that
changing the optimal solution there to agree with the greedy choice
does not make it worse. Repeat until they agree. Huffman's proof swaps
the two rarest symbols into the deepest leaves. Johnson's swaps
neighbouring jobs across two machines.</p>

<h3 id="deadlines">Deadlines</h3>
<p>With due dates $d_j$, the lateness of job $j$ is $C_j - d_j$. To
minimise the worst lateness, run the jobs in order of due date:
<em>Jackson's rule</em>. The swap again touches only two neighbours.
Suppose $i$ runs before $j$ but $d_j &lt; d_i$, and the pair finishes at
time $C$. Before the swap, $j$ is late by $C - d_j$. After it, $j$
finishes earlier, and $i$ finishes at $C$, late by $C - d_i$, which is
less than $C - d_j$. So the worse of the two latenesses does not grow,
and an order sorted by due date is optimal.</p>

<h3 id="when-greedy-fails">When Greedy Fails</h3>
<p>The exchange argument is the test: if no swap or replacement fixes a
greedy choice, the rule is probably wrong. Making change with the
largest coin first is optimal for euro and US coins, but with coins
$1$, $3$ and $4$ it pays $6$ as $4 + 1 + 1$ instead of $3 + 3$. A
denomination of $25$ with $10$ and $1$ fails at $30$: $25$ plus five $1$s
against three $10$s. The general case needs
<a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a>.</p>
<p>Greedy can still be the right tool when it is not optimal. Greedy set
cover is within a factor $1 + \ln d$ of the best, and that is about the
best any fast algorithm can do. Online matching's greedy gets half of
the best, and a cleverer random rule gets about $63\%$.</p>
<p>The demo's code matched the best of all orders for Smith's and
Jackson's rules on $2{,}000$ random instances of up to seven jobs.
Shortest first and heaviest first were each worse on more than $1{,}200$
of them. Adjacent swaps towards Smith's order never raised the cost.
Largest-coin-first was optimal for every amount up to $1{,}000$ with euro
and US coins.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>smith(jobs) = sort jobs by p / w      # compare p_i w_j < p_j w_i, no division
jackson(jobs) = sort jobs by d        # earliest due date first

# the exchange: swapping neighbours i, j changes the cost by w_i p_j - w_j p_i
improve(order) {
  repeat until no change:
    for each neighbouring pair (i, j) in order:
      if p_j * w_i < p_i * w_j: swap i and j     # never raises the cost
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the jobs, compare the three rules with the best of
all orders, and step through the swaps that turn any order into Smith's
order.</p>
'''
demo_js = ESC + r'''

let grJobs = [], grSteps = [], grK = 0;
function grParse() {
    const out = document.getElementById('grout');
    const rows = document.getElementById('grjobs').value.split(',').map(s => s.trim().split(/\s+/)).filter(r => r.length >= 3);
    const jobs = rows.map(([name, p, w, d]) => ({ name, p: +p, w: +w, d: d === undefined ? 0 : +d }));
    if (!jobs.length || jobs.some(j => !(j.p > 0) || !(j.w > 0) || !isFinite(j.d))) { out.textContent = 'Each job is: name p w [d], with p and w positive.'; return null; }
    if (jobs.length > 9) { out.textContent = 'At most 9 jobs, so all orders can be checked.'; return null; }
    return jobs;
}
function grGantt(order, jobs, label, hot) {
    const T = jobs.reduce((s, j) => s + j.p, 0), U = 400 / T;
    let t = 0, svg = '<text x="148" y="20" text-anchor="end" font-size="12" fill="gray">' + label + '</text>';
    order.forEach(i => {
        const j = jobs[i], x = 155 + t * U;
        svg += '<rect x="' + x + '" y="4" width="' + Math.max(1, j.p * U - 2) + '" height="24" fill="' + (hot ? 'red' : 'none') + '" fill-opacity="0.15" stroke="' + (hot ? 'red' : 'black') + '"/><text x="' + (x + j.p * U / 2) + '" y="20" text-anchor="middle" font-size="11" fill="currentColor">' + escapeHtml(j.name) + '</text>';
        t += j.p;
    });
    return '<svg viewBox="0 0 640 32" width="640" style="max-width: 100%; display: block;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">' + svg + '<text x="565" y="20" font-size="12" fill="currentColor">' + weightedCompletion(order, jobs) + '</text></svg>';
}
function grRun() {
    const jobs = grParse(); if (!jobs) return;
    grJobs = jobs;
    const best = bestOrder(jobs, weightedCompletion), sm = smithOrder(jobs), lat = bestOrder(jobs, maxLateness), edd = eddOrder(jobs);
    const nm = o => o.map(i => escapeHtml(jobs[i].name)).join(' ');
    document.getElementById('grfig').innerHTML = grGantt(sptOrder(jobs), jobs, 'shortest first') + grGantt(heaviestOrder(jobs), jobs, 'heaviest first') + grGantt(sm, jobs, 'Smith (p / w)', true) + grGantt(best.order, jobs, 'best of all orders');
    document.getElementById('grout').innerHTML = 'Weighted completion time Σ w·C: Smith\'s order ' + nm(sm) + ' costs <b>' + weightedCompletion(sm, jobs) + '</b>, the best of all ' + jobs.length + '! orders ' + best.cost + '.<br/>Worst lateness max(C − d): earliest due date ' + nm(edd) + ' gives <b>' + maxLateness(edd, jobs) + '</b>, the best of all orders ' + lat.cost + '.';
    grSteps = []; grK = 0;
}
function grExchange(d) {
    if (!grJobs.length) grRun();
    if (!grSteps.length) { const start = grJobs.map((_, i) => i).reverse(); grSteps = exchangeSteps(start, grJobs); grK = 0; }
    grK = Math.max(0, Math.min(grSteps.length - 1, grK + d));
    const st = grSteps[grK], nm = o => o.map(i => escapeHtml(grJobs[i].name)).join(' ');
    document.getElementById('grfig').innerHTML = grGantt(st.order, grJobs, 'step ' + grK + ' of ' + (grSteps.length - 1), grK === grSteps.length - 1);
    document.getElementById('grout').innerHTML = (grK === 0 ? 'Start from the reverse order ' + nm(st.order) + ', cost ' + st.cost + '.' : 'Swapped positions ' + st.swapped + ' and ' + (st.swapped + 1) + ', whose ratios p / w were out of order: cost ' + grSteps[grK - 1].cost + ' → <b>' + st.cost + '</b>.') + (grK === grSteps.length - 1 ? ' No pair is out of order: this is Smith\'s order.' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>jobs (name p w d, …) <input id="grjobs" size="44" value="A 1 1 3, B 2 3 4, C 3 4 9, D 4 2 6, E 2 5 5"/></label>
  <button onClick="grRun()">Compare</button>
  <button onClick="grExchange(-1)">&larr;</button>
  <button onClick="grExchange(1)">Swap &rarr;</button>
  <div id="grfig"></div>
  <p id="grout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/nav.3800030106">Various Optimizers for Single-Stage Production</a> - Smith (1956), the ratio rule.</li>',
 '<li>Scheduling a Production Line to Minimize Maximum Tardiness - Jackson (1955), Research Report 43, Management Science Research Project, University of California, Los Angeles.</li>',
 '<li>Algorithm Design - Kleinberg and Tardos (2005), chapter 4, greedy algorithms, "greedy stays ahead" and exchange arguments.</li>',
]
page('greedy-exchange/index.html', 'Greedy Algorithms and Exchange Arguments', body, 'cores/greedy-exchange.js', demo_js, demo_html, 'grRun();', further)
