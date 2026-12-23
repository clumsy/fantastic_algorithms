import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have five loads of laundry, one washing machine and one dryer.
Whatever the order, the washing machine runs without a break. But the
dryer stands idle whenever nothing has been washed for it yet. In which
order are you done first?</p>
<p>Johnson's rule answers this for any jobs on two machines
in sequence. Every job goes first through machine $A$, taking $a_i$, then
through machine $B$, taking $b_i$, and both machines process the jobs in
the same order. Which order finishes everything soonest? Trying all
orders is $n!$; Johnson showed in 1954 that sorting is enough. Jobs with
$a_i \le b_i$ go first, by increasing $a_i$; the others go last, by
decreasing $b_i$. It is one of the oldest results in scheduling theory,
it applies to any two-stage pipeline (cut then paint, print then bind,
compile then test), and it is a standard example of an exchange argument.
With three machines the problem is NP-hard. I like it because the rule
is just "get the second machine busy early, and leave it something short
to finish with".</p>

<h3 id="the-rule">The Rule</h3>
<p>Machine $A$ never waits: it runs the jobs back to back and is done
after $\sum a_i$. Machine $B$ waits at the start, until the first job
leaves $A$, and whenever it catches up with $A$. The order decides those
waits.</p>
<p>Take two jobs, one with $4$ hours on $A$ and $1$ on $B$, the other with
$1$ on $A$ and $4$ on $B$. In that order, $B$ waits until hour $4$ and is
done at hour $9$. The other way round it starts at hour $1$ and is done at
hour $6$.</p>
<p>A job that is quick on $A$ and long on $B$ is good to start with:
$B$ gets work soon and has a backlog. A job that is long on $A$ and quick
on $B$ is good to end with: once $A$ is done, $B$ has little left. Johnson's
rule makes this precise: among all jobs, find the smallest time on either
machine. If it is an $a_i$, schedule that job as early as possible; if it
is a $b_i$, as late as possible. Remove the job and repeat. Sorting the
two groups as above gives the same order in $O(n \log n)$.</p>
<img src="img/gantt.svg" alt="Gantt charts of five jobs on machines A and B: in the given order 1 to 5 machine B is idle for 4 units at the start and everything ends at 22; in Johnson's order 2, 5, 3, 1, 4 machine B starts after 1 unit and everything ends at 19" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="why-it-is-optimal">Why It Is Optimal</h3>
<p>Take any order and two neighbouring jobs $i$ then $j$ with
$\min(a_j, b_i) < \min(a_i, b_j)$, which breaks the rule. The time
between when $A$ starts $i$ and when $B$ finishes the pair depends only
on the pair and on when $B$ became free, and swapping them never makes it
later: the pair ends at the later of $a_i + a_j + b_j$, $a_i + b_i + b_j$
and the time $B$ was free plus $b_i + b_j$, and the swap replaces the first
two by $a_j + a_i + b_i$ and $a_j + b_j + b_i$.</p>
<p>Compare the two maxima. Each is the sum of all four times with one of
them left out, and the maximum leaves out the smaller. Before the swap that
is $\min(a_j, b_i)$, afterwards $\min(a_i, b_j)$. The second is larger, so
more is left out and the pair ends no later. Swapping such pairs one by one, like
bubble sort, reaches Johnson's order without ever getting worse, so it is
optimal. The tests compare it with every order for up to $7$ jobs; on
random instances the order the jobs were given in was up to $60\%$
longer.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>johnson(jobs) {
  first <- jobs with a <= b, sorted by a increasing
  last  <- jobs with a > b,  sorted by b decreasing
  return first followed by last
}

makespan(order) {
  tA <- 0; tB <- 0
  for job in order { tA <- tA + a; tB <- max(tB, tA) + b }
  return tB
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Edit the jobs as pairs of times, or draw random ones. The demo shows
the schedule in the order given and in Johnson's order, with the time
each finishes.</p>
'''
demo_js = ESC + r'''

const JS_COL = ['blue', 'darkorange', 'green', 'purple', 'gray', 'red', 'teal', 'brown'];   // drawn faint, so labels stay readable in every theme
function jsChart(jobs, order, label, y0, U) {
    const S = schedule(jobs, order), end = S.length ? S[S.length - 1].b[1] : 0;
    let svg = '<text x="10" y="' + (y0 - 6) + '" font-size="12">' + label + ': ' + order.map(i => i + 1).join(', ') + ' - finishes at ' + end + '</text>';
    ['A', 'B'].forEach((m, k) => {
        const y = y0 + k * 30;
        svg += '<text x="20" y="' + (y + 16) + '" font-size="11" fill="gray">' + m + '</text>';
        S.forEach(s => { const [st, en] = k ? s.b : s.a; svg += '<rect x="' + (35 + st * U) + '" y="' + y + '" width="' + Math.max(0.5, (en - st) * U) + '" height="22" fill="' + JS_COL[s.job % 8] + '" fill-opacity="0.22" stroke="' + JS_COL[s.job % 8] + '" stroke-width="1"/>' + ((en - st) * U > 12 ? '<text x="' + (35 + (st + en) / 2 * U) + '" y="' + (y + 15) + '" text-anchor="middle" font-size="10">' + (s.job + 1) + '</text>' : ''); });
    });
    svg += '<line x1="' + (35 + end * U) + '" y1="' + (y0 - 2) + '" x2="' + (35 + end * U) + '" y2="' + (y0 + 54) + '" stroke="red" stroke-dasharray="4,3"/>';
    return { svg, end };
}
function jsRun() {
    const out = document.getElementById('jsnote');
    try {
        const jobs = document.getElementById('jsj').value.split(/[;\n]+/).map(s => s.trim()).filter(Boolean).map(s => s.split(/[\s,]+/).map(Number));
        if (!jobs.length || jobs.some(j => j.length !== 2 || j.some(x => !Number.isFinite(x) || x < 0))) throw new Error('write jobs as "a, b" pairs separated by semicolons');
        const given = jobs.map((_, i) => i), J = johnson(jobs);
        const total = Math.max(makespan(jobs, given), makespan(jobs, J)), U = 420 / total;
        const g = jsChart(jobs, given, 'given order', 22, U), j = jsChart(jobs, J, "Johnson's order", 120, U);
        document.getElementById('jsfig').innerHTML = '<svg viewBox="0 0 480 190" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the two schedules">' + g.svg + j.svg + '</svg>';
        out.textContent = jobs.length + ' jobs: Johnson finishes at ' + j.end + ', the given order at ' + g.end + '. Machine A alone needs ' + jobs.reduce((s, x) => s + x[0], 0) + ' and machine B ' + jobs.reduce((s, x) => s + x[1], 0) + '.';
    } catch (e) { out.textContent = String(e.message || e); }
}
function jsRandom() { document.getElementById('jsj').value = Array.from({ length: 8 }, () => (1 + Math.floor(Math.random() * 9)) + ', ' + (1 + Math.floor(Math.random() * 9))).join('; '); jsRun(); }
'''
demo_html = r'''
<div id="demo">
  <p><label>jobs (time on A, time on B) <input id="jsj" value="4, 2; 1, 5; 6, 6; 3, 1; 2, 4" size="40" onchange="jsRun()" /></label>
  <button onClick="jsRun()">Schedule</button> <button onClick="jsRandom()">Random jobs</button></p>
  <div id="jsfig"></div>
  <p id="jsnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/nav.3800010110">Optimal Two- and Three-Stage Production Schedules with Setup Times Included</a> - Johnson (1954).</li>',
]
page('johnson-scheduling/index.html', "Johnson's Rule for Two-Machine Scheduling", body, 'cores/johnson-scheduling.js', demo_js, demo_html, 'jsRun();', further)
