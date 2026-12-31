import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have asked five people what they earn in a month, and you take the one in the middle. How far off could that be? If you asked five others, you would get another number. But you can't ask everybody in town, you have only these five.</p>
<p>So do something that sounds like cheating. Write the five numbers on slips of paper and put them in a hat. Draw one, write it down, and <em>put it back</em>. Do that five times, and you have a new set of five. Look at the one in the middle again.</p>
<p>Do it a thousand times, and you see how much the result jumps about. That is how sure you can be.</p>
<p>Bradley Efron had this idea in 1979, when computers became fast enough for it. Today it tells companies whether a new web page is really better, and it puts the error bars on test results of language models.</p>
<p>I like it because it seems to get something from nothing, and then mostly works.</p>

<h3 id="the-plug-in-idea">Five Slips in a Hat</h3>
<p>The five people earn $1{,}800$, $2{,}200$, $2{,}500$, $3{,}100$ and $7{,}000$ euros. The one in the middle has $2{,}500$. This is called the median. Now draw:</p>
<table class="steps">
<thead><tr><th>the five draws, sorted</th><th>middle</th></tr></thead>
<tbody>
<tr><td>1,800 &nbsp; 2,500 &nbsp; 2,500 &nbsp; 3,100 &nbsp; 7,000</td><td class="result">2,500</td></tr>
<tr><td>1,800 &nbsp; 2,200 &nbsp; 2,200 &nbsp; 3,100 &nbsp; 7,000</td><td class="result">2,200</td></tr>
<tr><td>2,500 &nbsp; 3,100 &nbsp; 3,100 &nbsp; 7,000 &nbsp; 7,000</td><td class="result">3,100</td></tr>
<tr><td colspan="2">and so on, a thousand times</td></tr>
</tbody>
</table>
<p>Some slips come twice, and some don't come at all. In a thousand rounds you get about this:</p>
<table class="steps">
<thead><tr><th>middle</th><th>how often</th></tr></thead>
<tbody>
<tr><td>1,800</td><td>58</td></tr>
<tr><td>2,200</td><td>260</td></tr>
<tr><td>2,500</td><td>364</td></tr>
<tr><td>3,100</td><td>260</td></tr>
<tr><td>7,000</td><td>58</td></tr>
</tbody>
</table>
<p><b>So how sure are you?</b> In nearly nine of ten rounds the middle was between $2{,}200$ and $3{,}100$. But one time in $17$ it was $7{,}000$. Five people don't tell you much, and now you can say how little.</p>
<p><b>Why put the slip back?</b> Otherwise you would draw all five every time and always get the same set.</p>

<h3 id="intervals">Thirty Phone Calls</h3>
<p>With more numbers it gets useful. You called a hotline $30$ times and noted how many minutes you had to wait. The middle one is $5.9$ minutes. Now draw $30$ slips, and do that $2{,}000$ times:</p>
<img src="img/hist.svg" alt="above, thirty grey dots, the waiting times; below, a lumpy picture of the 2,000 middles, most of them between 3.5 and 10.9 minutes in red, and a blue line at the true middle of 6.9 minutes"/>
<p>Sort the $2{,}000$ results and cut off the lowest $50$ and the highest $50$. What is left goes from $3.5$ to $10.9$ minutes. So you say that the middle waiting time lies there, and that in $95$ of $100$ cases you will be right with something like this.</p>
<p>The numbers in this example come from a computer, so we know the truth. It is $6.9$ minutes, and it is inside.</p>
<p><b>You didn't need a formula.</b> For an average there is one in every textbook, and it gives nearly the same. But for a median, a ratio or the score of a whole program there is none that is simple. The hat doesn't care what you compute.</p>

<h3 id="why-it-works">Why It Works at All</h3>
<p>You would like to go back to the town and ask again. You can't. But your slips are a small picture of the town. If many people in town earn about $2{,}500$, there are many such slips in your hat.</p>
<p>So a draw from the hat is nearly like a visit to the town. You can't learn anything new about the town from it. But you learn how much a result jumps when you take a handful at random.</p>
<p><b>More rounds don't replace more people.</b> A few thousand rounds are enough. After that you know very exactly what is in your hat. What isn't in it, you will never draw.</p>

<h3 id="where-it-fails">When It Goes Wrong</h3>
<p>We tried it on numbers where we knew the truth. If a method says "$95$ of $100$", how often was it really right?</p>
<table class="steps">
<thead><tr><th>30 numbers each time</th><th>right</th></tr></thead>
<tbody>
<tr><td>median</td><td>94%</td></tr>
<tr><td>average, with the hat</td><td>91%</td></tr>
<tr><td>average, with the formula</td><td>90%</td></tr>
<tr><td>largest number</td><td class="result">0%</td></tr>
</tbody>
</table>
<p><b>It can't find the largest.</b> No draw is ever larger than your largest slip. But somewhere in town there is almost certainly somebody who earns more. So never use it for a maximum, or for anything that hangs on one or two extreme values.</p>
<p><b>It needs separate things.</b> If you asked ten families with three people each, draw whole families and not single people. For measurements one after the other, such as the temperature every hour, draw whole days.</p>
<p><b>With very few numbers it is too sure of itself.</b> With ten or fewer, trust it only roughly.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Take it whenever somebody asks how sure you are:</p>
<ul>
<li><b>Is the new page better?</b> Draw from the visitors of the old page and from those of the new one, and compute the difference each time. If it is above zero in $97$ of $100$ rounds, it probably is.</li>
<li><b>Is model A better than model B?</b> Both answered the same $500$ questions. Draw questions, and take both answers to each question that you draw.</li>
<li><b>Family trees of animals.</b> Biologists draw places in the genes and build the tree again. If a branch is there in $95$ of $100$ trees, they trust it.</li>
</ul>
<p>In books this is called the bootstrap, and one round is a resample. To cut off the ends like above gives the percentile interval. Another way is the basic interval. It takes how far the results lie from your own number and turns that round. If the picture is symmetric, both are the same.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>how_sure(numbers, compute) {
  repeat 2000 times {
    draw <- as many as there are numbers,
            each from all of them
    put compute(draw) into results
  }
  sort results
  cut off the lowest and the highest 2.5%
  return the ends of what is left
}

# the other way: turned round your own number
basic(numbers, compute) {
  (low, high) <- how_sure(numbers, compute)
  own <- compute(numbers)
  return 2 * own - high, 2 * own - low
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The page makes up some numbers, draws from them $2{,}000$ times, and shows where the results lie. The truth is blue. "Repeat" does the whole thing for $200$ new sets of numbers and counts how often the truth was inside. Try it with the maximum, too.</p>
'''
demo_js = ESC + r'''

const BS_DIST = { exponential: [() => -Math.log(1 - Math.random()), { mean: 1, median: Math.LN2, maximum: Infinity }],
                  uniform: [() => Math.random(), { mean: 0.5, median: 0.5, maximum: 1 }],
                  normal: [() => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()), { mean: 0, median: 0, maximum: Infinity }] };
const BS_STAT = { mean, median, maximum };
function bsOpts() { return { d: document.getElementById('bsd').value, s: document.getElementById('bss').value, n: Number(document.getElementById('bsn').value) }; }
function bsOnce() {
    const { d, s, n } = bsOpts(), gen = BS_DIST[d][0], stat = BS_STAT[s], truth = BS_DIST[d][1][s];
    const a = Array.from({ length: n }, gen), boot = bootstrap(a, stat, 2000), est = stat(a);
    const P = percentileInterval(boot), Bi = basicInterval(est, boot), s2 = boot.slice().sort((x, y) => x - y);
    const lo = Math.min(s2[0], Bi[0], isFinite(truth) ? truth : s2[0]), hi = Math.max(s2[s2.length - 1], Bi[1], isFinite(truth) ? truth : s2[0]), X = v => 20 + 340 * (v - lo) / (hi - lo || 1);
    const bins = new Array(50).fill(0); boot.forEach(v => bins[Math.min(49, Math.floor((v - lo) / (hi - lo || 1) * 50))]++);
    const top = Math.max(...bins);
    let svg = '<svg viewBox="0 0 380 210" width="380" height="210" xmlns="http://www.w3.org/2000/svg">';
    bins.forEach((c, i) => svg += '<rect x="' + (20 + i * 6.8).toFixed(1) + '" y="' + (170 - 130 * c / top).toFixed(1) + '" width="5.8" height="' + (130 * c / top).toFixed(1) + '" fill="#eeeeee" stroke="gray" stroke-width="0.5"/>');
    const mark = (v, col, y, t) => svg += '<line x1="' + X(v).toFixed(1) + '" y1="' + y + '" x2="' + X(v).toFixed(1) + '" y2="172" stroke="' + col + '" stroke-dasharray="4,3"/><text x="' + X(v).toFixed(1) + '" y="' + (y - 3) + '" font-size="11" text-anchor="middle" fill="' + col + '">' + t + '</text>';
    mark(P[0], 'red', 30, 'pct'); mark(P[1], 'red', 30, 'pct'); mark(Bi[0], 'darkgreen', 50, 'basic'); mark(Bi[1], 'darkgreen', 50, 'basic');
    if (isFinite(truth)) svg += '<line x1="' + X(truth).toFixed(1) + '" y1="20" x2="' + X(truth).toFixed(1) + '" y2="172" stroke="blue" stroke-width="2"/>';
    svg += '<line x1="20" y1="172" x2="360" y2="172" stroke="black"/><text x="20" y="190" font-size="11">' + lo.toFixed(2) + '</text><text x="360" y="190" font-size="11" text-anchor="end">' + hi.toFixed(2) + '</text>';
    document.getElementById('bsfig').innerHTML = svg + '</svg>';
    document.getElementById('bsout').textContent = 'Your ' + n + ' numbers have the ' + s + ' ' + est.toFixed(3) + '. The middle 95% of the draws go from ' + P[0].toFixed(3) + ' to ' + P[1].toFixed(3) + ' (turned round: ' + Bi[0].toFixed(3) + ' to ' + Bi[1].toFixed(3) + ').' + (isFinite(truth) ? ' The truth is ' + truth.toFixed(3) + '.' : ' These numbers have no largest one.');
}
function bsRepeat() {
    const { d, s, n } = bsOpts(), gen = BS_DIST[d][0], stat = BS_STAT[s], truth = BS_DIST[d][1][s];
    if (!isFinite(truth)) { document.getElementById('bsout').textContent = 'These numbers have no largest one, so there is nothing to find.'; return; }
    let p = 0, b = 0;
    for (let t = 0; t < 200; t++) { const a = Array.from({ length: n }, gen), boot = bootstrap(a, stat, 500), P = percentileInterval(boot), Bi = basicInterval(stat(a), boot); if (P[0] <= truth && truth <= P[1]) p++; if (Bi[0] <= truth && truth <= Bi[1]) b++; }
    document.getElementById('bsout').textContent = '200 times ' + n + ' new numbers: the true ' + s + ' was inside in ' + (p / 2).toFixed(1) + '% of them, and with the other way in ' + (b / 2).toFixed(1) + '%. It should be 95%.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Numbers <select id="bsd" onchange="bsOnce()"><option value="exponential" selected>like waiting times</option><option value="uniform">even from 0 to 1</option><option value="normal">bell curve</option></select></label>
  <label>compute <select id="bss" onchange="bsOnce()"><option>mean</option><option selected>median</option><option>maximum</option></select></label>
  <label>how many <select id="bsn" onchange="bsOnce()"><option>10</option><option selected>30</option><option>100</option></select></label>
  <button onClick="bsOnce()">New numbers</button> <button onClick="bsRepeat()">Repeat 200 times</button></p>
  <div id="bsfig"></div>
  <p id="bsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176344552">Bootstrap Methods: Another Look at the Jackknife</a> - Efron (1979), Annals of Statistics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176345637">Some Asymptotic Theory for the Bootstrap</a> - Bickel and Freedman (1981), Annals of Statistics: when it works.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1987.10478410">Better Bootstrap Confidence Intervals</a> - Efron (1987), Journal of the American Statistical Association: the BCa interval.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-1-4899-4541-9">An Introduction to the Bootstrap</a> - Efron and Tibshirani (1993), the standard book.</li>',
]
page('bootstrap/index.html', 'Bootstrap: Confidence Intervals by Resampling', body, 'cores/bootstrap.js', demo_js, demo_html, 'bsOnce();', further)
