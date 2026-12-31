import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>It is laundry day. You have five loads, one washing machine and one dryer. Each load has to be washed first and then dried. In which order are you done soonest?</p>
<p>At first it seems to make no difference. The washing machine runs without a break anyway. But the dryer has to wait until something is washed, and sometimes it waits much too long.</p>
<p>You could try all orders. With five loads there are $120$, and with ten there are already more than three million. You don't have to. A simple rule tells you the best order at once.</p>
<p>It fits everything that goes through two stations, one after the other. Cut and then paint, print and then bind, download and then unpack.</p>
<p>I like it because you can work through the rule with a pencil in a minute, and nobody can do better.</p>

<h3 id="two-loads">Shirts or Towels First?</h3>
<p>Let us begin with only two loads. The shirts take 60 minutes to wash and 20 to dry. The towels take 30 minutes to wash and 60 to dry.</p>
<table class="steps words">
<thead><tr><th>order</th><th>washing</th><th>drying</th><th>done after</th></tr></thead>
<tbody>
<tr><td rowspan="2">shirts first</td><td>shirts 0 to 60</td><td>60 to 80</td><td></td></tr>
<tr><td>towels 60 to 90</td><td>90 to 150</td><td>150 minutes</td></tr>
<tr><td rowspan="2">towels first</td><td>towels 0 to 30</td><td>30 to 90</td><td></td></tr>
<tr><td>shirts 30 to 90</td><td>90 to 110</td><td class="result">110 minutes</td></tr>
</tbody>
</table>
<p>The same work, and 40 minutes less. Why? While the second load is being washed, the first one is being dried. <b>What happens at the same time is saved.</b> With the shirts first that is only 20 minutes, because then they are dry. With the towels first it is a whole hour.</p>
<p>So a good beginning is a load that is quickly washed and takes long to dry. The dryer soon has something to do, and it stays busy. And a good end is a load that dries quickly. When the washing is over, there is hardly anything left.</p>

<h3 id="the-rule">All Five Loads</h3>
<p>Here are all five, with the minutes for washing and drying:</p>
<table class="steps">
<thead><tr><th></th><th>washing</th><th>drying</th></tr></thead>
<tbody>
<tr><td>shirts</td><td>60</td><td>20</td></tr>
<tr><td>towels</td><td>30</td><td>60</td></tr>
<tr><td>jeans</td><td>40</td><td>50</td></tr>
<tr><td>wool</td><td>50</td><td>10</td></tr>
<tr><td>bedding</td><td>50</td><td>40</td></tr>
</tbody>
</table>
<p>Look for the smallest number in the whole table. If it is under washing, this load goes <b>as far to the front</b> as possible. If it is under drying, it goes <b>as far to the back</b> as possible. Cross it out and look for the next one.</p>
<table class="steps words">
<thead><tr><th>smallest</th><th>so</th><th>order</th></tr></thead>
<tbody>
<tr><td>10, drying</td><td>wool goes last</td><td>· · · · wool</td></tr>
<tr><td>20, drying</td><td>shirts before it</td><td>· · · shirts, wool</td></tr>
<tr><td>30, washing</td><td>towels go first</td><td>towels · · shirts, wool</td></tr>
<tr><td>40, washing</td><td>jeans go next</td><td>towels, jeans · shirts, wool</td></tr>
<tr><td>40, drying</td><td>bedding, the last gap</td><td class="result">towels, jeans, bedding, shirts, wool</td></tr>
</tbody>
</table>
<p>In the order of the list it would have taken 270 minutes. Now it takes 240:</p>
<img src="img/gantt.svg" alt="two charts with washing above and drying below; in the order of the list the dryer waits 60 minutes at the start and again in between, and everything ends after 270 minutes; in the new order the dryer starts after 30 minutes and everything ends after 240"/>
<p>Can it be done even faster? No. Washing alone takes 230 minutes, and after that the last load still has to be dried. The quickest one needs 10.</p>

<h3 id="why-it-is-optimal">Why Nobody Can Do Better</h3>
<p>Take any order and look at two loads that follow each other. While the second one is washed, the first one is dried. So what can be saved is the smaller of these two times.</p>
<p>Swap the two, and it is the smaller of the two other times. If that is more, the swap helps, or at least it does no harm. For the loads before them nothing changes, and those after them can only begin earlier.</p>
<p>Now do that again and again, wherever two neighbours are the wrong way round. In the end there is nothing left to swap, and that is the order of our rule. So from any order you get to this one, and on the way it never gets worse. This kind of thinking is worth knowing. There is <a href="../greedy-exchange/index.html">a post of its own</a> about it.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many stations there are:</p>
<ul>
<li><b>Two stations, one after the other.</b> Take this rule.</li>
<li><b>Only one station.</b> Then you are always done at the same time. If you want as little waiting as possible, do the short jobs first.</li>
<li><b>Three stations or more.</b> Then no quick way is known that is always the best. For three, people often pretend that the first two are one and the last two are one, and use this rule. That gives a good order.</li>
<li><b>Two washing machines side by side.</b> That is a different question. Now you have to share out the loads so that both are busy for about the same time.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>There has to be room for the wet laundry.</b> Between the machines loads may pile up. If there is no basket, the washing machine has to wait too, and then the rule isn't right any more.</p>
<p><b>Nobody may be in a hurry.</b> The rule only asks when everything is done. If the shirts are needed at noon, you have to plan in a different way.</p>
<p><b>Equal numbers.</b> If a load takes the same time in both machines, you may count it as either kind. It makes no difference to the end.</p>
<p><b>Short in both machines.</b> A load that takes 5 minutes each goes to the front or to the back. Both are right, but in the middle it may cost time.</p>
<p>Selmer Johnson published the rule in 1954. It is one of the first results about planning work with mathematics.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_order(loads) {     # with washing and drying time
  front <- loads with washing &lt;= drying,
           shortest washing first
  back <- all the others, longest drying first
  return front, then back
}

done_after(order) {
  washer <- 0
  dryer <- 0
  for each load in order {
    washer <- washer + its washing time
    dryer <- max(dryer, washer) + its drying time
  }
  return dryer
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the five loads from above, each with its time for washing and for drying. Change the numbers or draw some new ones. Above you see the order of the list and below the best one. How much is saved at most?</p>
'''
demo_js = ESC + r'''

const JS_COL = ['blue', 'darkorange', 'teal', 'purple', 'gray', 'brown', 'deeppink', 'navy'];   // drawn faint, so labels stay readable in every theme
function jsChart(jobs, order, label, y0, U) {
    const S = schedule(jobs, order), end = S.length ? S[S.length - 1].b[1] : 0;
    let svg = '<text x="10" y="' + (y0 - 6) + '" font-size="12">' + label + ': ' + order.map(i => i + 1).join(', ') + ', done after ' + end + '</text>';
    ['wash', 'dry'].forEach((m, k) => {
        const y = y0 + k * 30;
        svg += '<text x="4" y="' + (y + 16) + '" font-size="12" fill="gray">' + m + '</text>';
        S.forEach(s => { const [st, en] = k ? s.b : s.a; svg += '<rect x="' + (35 + st * U) + '" y="' + y + '" width="' + Math.max(0.5, (en - st) * U) + '" height="22" fill="' + JS_COL[s.job % 8] + '" fill-opacity="0.22" stroke="' + JS_COL[s.job % 8] + '" stroke-width="1"/>' + ((en - st) * U > 12 ? '<text x="' + (35 + (st + en) / 2 * U) + '" y="' + (y + 15) + '" text-anchor="middle" font-size="10">' + (s.job + 1) + '</text>' : ''); });
    });
    svg += '<line x1="' + (35 + end * U) + '" y1="' + (y0 - 2) + '" x2="' + (35 + end * U) + '" y2="' + (y0 + 54) + '" stroke="darkorange" stroke-width="2" stroke-dasharray="4,3"/>';
    return { svg, end };
}
function jsRun() {
    const out = document.getElementById('jsnote');
    try {
        const jobs = document.getElementById('jsj').value.split(/[;\n]+/).map(s => s.trim()).filter(Boolean).map(s => s.split(/[\s,]+/).map(Number));
        if (!jobs.length || jobs.some(j => j.length !== 2 || j.some(x => !Number.isFinite(x) || x < 0))) throw new Error('Write two numbers for each load, such as 60, 20, and a semicolon between the loads.');
        const given = jobs.map((_, i) => i), J = johnson(jobs);
        const total = Math.max(makespan(jobs, given), makespan(jobs, J)), U = 420 / total;
        const g = jsChart(jobs, given, 'order of the list', 22, U), j = jsChart(jobs, J, "best order", 120, U);
        document.getElementById('jsfig').innerHTML = '<svg viewBox="0 0 480 190" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the two schedules">' + g.svg + j.svg + '</svg>';
        out.textContent = 'In the order of the list it takes ' + g.end + ' minutes, and in the best order ' + j.end + '. The washing alone takes ' + jobs.reduce((s, x) => s + x[0], 0) + ' and the drying ' + jobs.reduce((s, x) => s + x[1], 0) + '.';
    } catch (e) { out.textContent = String(e.message || e); }
}
function jsRandom() { document.getElementById('jsj').value = Array.from({ length: 8 }, () => 10 * (1 + Math.floor(Math.random() * 9)) + ', ' + 10 * (1 + Math.floor(Math.random() * 9))).join('; '); jsRun(); }
'''
demo_html = r'''
<div id="demo">
  <p><label>loads (washing, drying) <input id="jsj" value="60, 20; 30, 60; 40, 50; 50, 10; 50, 40" size="40" onchange="jsRun()" /></label>
  <button onClick="jsRun()">Plan</button> <button onClick="jsRandom()">Other loads</button></p>
  <div id="jsfig"></div>
  <p id="jsnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/nav.3800010110">Optimal Two- and Three-Stage Production Schedules with Setup Times Included</a> - Johnson (1954).</li>',
]
page('johnson-scheduling/index.html', "Johnson's Rule for Two-Machine Scheduling", body, 'cores/johnson-scheduling.js', demo_js, demo_html, 'jsRun();', further)
