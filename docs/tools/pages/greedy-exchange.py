import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two people are waiting at the copier, one with a single page and one with a hundred. Who should go first? If it is the one with a hundred, the other
waits for a hundred pages. If it is the one with the single page, the other waits for one.</p>
<p>You have just made a proof. You compared two neighbours and swapped them because it helped. With the same step you can sort a whole queue, plan a workshop, or
find out that a simple rule is wrong.</p>
<p>Such rules are called greedy. They take what looks best now and never change their mind. They are short and fast, and often they are wrong. The swap tells
you which ones you can trust.</p>
<p>I like it because it turns "this looks right" into a proof of two lines.</p>

<h3 id="the-weighted-completion-time">Three Machines in the Workshop</h3>
<p>Three broken machines are waiting for repair, and you can do one at a time. While a machine stands still, it costs money every hour:</p>
<table class="steps">
<thead><tr><th>machine</th><th>hours</th><th>cost per hour</th></tr></thead>
<tbody>
<tr><td>A</td><td>1</td><td>1</td></tr>
<tr><td>B</td><td>2</td><td>3</td></tr>
<tr><td>C</td><td>3</td><td>4</td></tr>
</tbody>
</table>
<p>Which one first? You could take the shortest first, to get it out of the way. Then $A$ is ready after $1$ hour, $B$ after $3$ and $C$ after $6$, and together
they cost $1 \cdot 1 + 3 \cdot 3 + 6 \cdot 4 = 34$. Or you take the most expensive first. That costs $33$. Both sound sensible, and both are wrong:</p>
<img src="img/orders.svg" alt="the three repairs in three orders: shortest first, A B C, costs 34; most expensive first, C B A, costs 33; and by hours divided by cost, B C A, costs 32" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="the-exchange-argument">Swap Two Neighbours</h3>
<p>Look at $C$ and then $B$ in the second order. What happens if you swap them? For $A$ nothing changes, because it starts when both are done.</p>
<p>$B$ is ready $3$ hours earlier, and that saves $3 \cdot 3 = 9$. $C$ is ready $2$ hours later, and that costs $2 \cdot 4 = 8$. So you save $1$, and the
$33$ becomes $32$.</p>
<p><b>That gives you the rule.</b> Divide the hours by the cost. $B$ has $\frac{2}{3}$, $C$ has $\frac{3}{4}$ and $A$ has $1$. The smallest goes first. Whenever a
larger one stands directly before a smaller one, the swap helps.</p>
<p><b>And why is the whole order the best then?</b> Take any other order. Somewhere in it a larger one stands directly before a smaller one. Swap them, and it gets
cheaper. So no other order can be the best. This is Smith's rule, from 1956. In general, swapping $i$ and then $j$ changes the cost by
$w_i p_j - w_j p_i$, with $p$ for the hours and $w$ for the cost of one hour.</p>

<h3 id="how-to-check-a-rule">How to Check a Greedy Rule</h3>
<p>It is always the same three steps:</p>
<ol>
<li>Take the best solution, whatever it is.</li>
<li>Find the first place where it does something else than your rule.</li>
<li>Change it there so that it follows the rule. Show that it doesn't get worse.</li>
</ol>
<p>If you can always do the third step, you can go on until the best solution is the one of your rule. So your rule is as good as the best.</p>
<p><b>Try it on a meeting room.</b> You want as many meetings in it as possible. The rule is to take the one that ends first, then the next one that still fits, and so
on. Now take the best plan. Its first meeting ends at the same time as yours or later. Put yours in its place. It still fits, and there are as many
meetings as before.</p>
<p>In this way you can also prove <a href="../huffman-coding/index.html">Huffman Coding</a> and <a href="../johnson-scheduling/index.html">Johnson's Rule for
Two-Machine Scheduling</a>.</p>

<h3 id="deadlines">With Deadlines</h3>
<p>Now each machine was promised for a certain hour, and the worst delay should be as small as possible. Take the one with the earliest deadline first. How long it takes
doesn't matter at all.</p>
<p><b>Swap again.</b> Say that a machine with a late deadline stands directly before one with an early deadline. After the swap the early one is ready sooner. The late
one is now ready when both are done, which is when the other one was ready before. But its deadline is later, so its delay is smaller than that one was. The
worst delay hasn't grown. This is Jackson's rule, from 1955.</p>

<h3 id="when-greedy-fails">When It Fails</h3>
<p>You want to pay with as few coins as possible. The rule is to take the largest coin that fits. With euros it is always right. But with coins of $1$, $3$ and $4$ it
pays $6$ as $4 + 1 + 1$, and $3 + 3$ would do.</p>
<p><b>The swap shows you why.</b> Take the best solution, $3 + 3$. Your rule wants a $4$ in it. But you can't put in a $4$ for a $3$ and have as few coins as before.
The third step breaks.</p>
<p><b>What do you do then?</b> Try all the possibilities, but each only once. This is
<a href="../dynamic-programming/index.html">Dynamic Programming</a>. Or be content with an answer that is only good. In
<a href="../approximation-algorithms/index.html">Set Cover and Vertex Cover Approximations</a> a greedy rule isn't perfect, but you know how far off it can
be.</p>
<p><b>Test it before you prove it.</b> Let a program try all the orders for small examples, and compare. A wrong rule usually fails after a few tries. Taking the shortest
first was wrong in more than half of $2{,}000$ random examples.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># hours p, cost per hour w: smallest p / w first
# i before j if p_i * w_j &lt; p_j * w_i, no division
cheapest(jobs) = sort jobs by p / w

# the smallest worst delay
on_time(jobs)  = sort jobs by deadline

# as many meetings as possible
meetings(list) {
  free <- 0
  for m in list, sorted by when they end {
    if m starts at free or later {
      take m
      free <- end of m
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the three machines, each with its hours, its cost per hour and its deadline. Add more of them. The arrows start with a bad order
and swap neighbours until nothing helps any more.</p>
'''
demo_js = ESC + r'''

let grJobs = [], grSteps = [], grK = 0;
function grParse() {
    const out = document.getElementById('grout');
    const rows = document.getElementById('grjobs').value.split(',').map(s => s.trim().split(/\s+/)).filter(r => r.length >= 3);
    const jobs = rows.map(([name, p, w, d]) => ({ name, p: +p, w: +w, d: d === undefined ? 0 : +d }));
    if (!jobs.length || jobs.some(j => !(j.p > 0) || !(j.w > 0) || !isFinite(j.d))) { out.textContent = 'Write a name and then the hours, the cost and the deadline.'; return null; }
    if (jobs.length > 9) { out.textContent = 'At most 9 of them, so that all orders can be tried.'; return null; }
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
    document.getElementById('grfig').innerHTML = grGantt(sptOrder(jobs), jobs, 'shortest first') + grGantt(heaviestOrder(jobs), jobs, 'most expensive first') + grGantt(sm, jobs, 'hours / cost', true) + grGantt(best.order, jobs, 'the best of all');
    document.getElementById('grout').innerHTML = 'By hours divided by cost, ' + nm(sm) + ', it costs <b>' + weightedCompletion(sm, jobs) + '</b>. The best of all orders costs ' + best.cost + '.<br/>By deadline, ' + nm(edd) + ', the worst delay is <b>' + maxLateness(edd, jobs) + '</b>. The best of all orders has ' + lat.cost + '.';
    grSteps = []; grK = 0;
}
function grExchange(d) {
    if (!grJobs.length) grRun();
    if (!grSteps.length) { const start = grJobs.map((_, i) => i).reverse(); grSteps = exchangeSteps(start, grJobs); grK = 0; }
    grK = Math.max(0, Math.min(grSteps.length - 1, grK + d));
    const st = grSteps[grK], nm = o => o.map(i => escapeHtml(grJobs[i].name)).join(' ');
    document.getElementById('grfig').innerHTML = grGantt(st.order, grJobs, 'step ' + grK + ' of ' + (grSteps.length - 1), grK === grSteps.length - 1);
    document.getElementById('grout').innerHTML = (grK === 0 ? 'Start with ' + nm(st.order) + ', which costs ' + st.cost + '.' : 'Places ' + st.swapped + ' and ' + (st.swapped + 1) + ' were swapped. Instead of ' + grSteps[grK - 1].cost + ' it costs <b>' + st.cost + '</b> now.') + (grK === grSteps.length - 1 ? ' No swap helps any more.' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>name, hours, cost, deadline <input id="grjobs" size="30" value="A 1 1 6, B 2 3 4, C 3 4 3"/></label>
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
