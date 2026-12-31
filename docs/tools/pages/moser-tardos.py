import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>There is a wedding with two large tables and a thousand guests. Everybody in the family has a wish. Grandma would like Ann at table 1, or at least Bob at table 1, or Cleo at table 2. One of the three is enough for her.</p>
<p>Such a wish is easy to fulfil. But there are hundreds of them, and the same guests turn up in several. Is there a plan with which everybody is happy? And how do you find it?</p>
<p>The way is almost too simple. Seat everybody by the toss of a coin. If a wish isn't fulfilled, <b>toss again for the guests in this one wish</b>. And so on, until nobody complains any more.</p>
<p>In the same way you can share out radio channels, plan times for exams or send packets through a network without jams.</p>
<p>I like it because you would never expect it to come to an end. And then it is done after a moment.</p>

<h3 id="three-wishes">Six Guests and Three Wishes</h3>
<p>For each wish it is enough if one of its three points comes true:</p>
<ul>
<li><b>Grandma:</b> Ann at 1, or Bob at 1, or Cleo at 2.</li>
<li><b>Uncle:</b> Cleo at 1, or Dan at 2, or Eve at 1.</li>
<li><b>Aunt:</b> Eve at 2, or Finn at 1, or Ann at 2.</li>
</ul>
<p>Now toss a coin for each guest. I have done that, and then tossed again for three guests each time:</p>
<table class="steps words">
<thead><tr><th>Ann</th><th>Bob</th><th>Cleo</th><th>Dan</th><th>Eve</th><th>Finn</th><th>who complains?</th></tr></thead>
<tbody>
<tr><td>2</td><td>2</td><td>1</td><td>1</td><td>2</td><td>2</td><td>Grandma</td></tr>
<tr><td class="result">1</td><td class="result">2</td><td class="result">2</td><td>1</td><td>2</td><td>2</td><td>Uncle</td></tr>
<tr><td>1</td><td>2</td><td class="result">2</td><td class="result">1</td><td class="result">1</td><td>2</td><td>Aunt</td></tr>
<tr><td class="result">1</td><td>2</td><td>2</td><td>1</td><td class="result">1</td><td class="result">1</td><td>nobody</td></tr>
</tbody>
</table>
<p>The numbers in bold are the ones that were tossed again. When Grandma was happy, it was Uncle's turn to complain, because Cleo had moved. That can happen. But after three rounds everything was all right.</p>

<h3 id="resampling">Why Not Toss for Everybody Again?</h3>
<p>Because you would spoil what is already good. With a thousand wishes of seven points each, nearly all are fulfilled at the first go. Only about eight are not. If you toss for everybody again, there are eight others. To have none at all by chance, you would have to try two and a half thousand times. And with ten thousand wishes you would never get there.</p>
<p>If you toss again only for the guests in one wish, nothing changes for all the others. Only a wish that shares a guest with it can get worse:</p>
<img src="img/step.svg" alt="eight guests above and six wishes below, each joined to three guests; wish 3 isn't fulfilled and is orange, and its three guests are tossed again; only wishes 4 and 5 share a guest with it and are dashed"/>

<h3 id="the-local-lemma">When Does It Come to an End?</h3>
<p>That depends on two things. How rarely is a wish <em>not</em> fulfilled? And with how many others does it share guests?</p>
<p>Take wishes with seven points. By chance all seven go wrong only once in $2^7 = 128$. So if you toss again, the wish is almost certainly fulfilled. But a neighbour may break, and each of them does so about once in $128$. If a wish has at most $46$ neighbours, less than half a new complaint comes on average for each one that is settled. So there are fewer and fewer.</p>
<p>That is the rule for it. If each wish goes wrong with the chance $p$ and has at most $d$ neighbours, and if</p>
<p>$$e \cdot p \cdot (d + 1) \le 1, \qquad e \approx 2.718,$$</p>
<p>then there is a plan that makes everybody happy, <b>no matter how many wishes there are</b>. And tossing again finds it quickly. For $m$ wishes it takes at most $m / d$ rounds on average.</p>
<p>In the demo there are ten thousand wishes. It is usually done after about a hundred rounds.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how much the wishes get in each other's way:</p>
<ul>
<li><b>Each wish is easy, and it shares its guests with only a few others.</b> Take this.</li>
<li><b>Each wish has only two points.</b> Then you needn't toss at all. That can be <a href="../two-sat/index.html">solved exactly and quickly</a>.</li>
<li><b>Each wish has the form "if these, then that one".</b> That is <a href="../horn-sat/index.html">easy too</a>.</li>
<li><b>Short wishes and many of them for each guest.</b> Then it is really difficult. Take a SAT solver, a program made just for that.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Sometimes there is no plan.</b> Then you toss for ever and never find out. So give up after a certain number of rounds.</p>
<p><b>Toss for all guests of the wish,</b> not only for one. Otherwise the promise doesn't hold, even though it often works.</p>
<p><b>Only look at the neighbours.</b> After each round you needn't check all the wishes. Those that have nothing to do with these guests are as before.</p>
<p><b>The rule is careful.</b> Often it still works if there are more neighbours. But then nobody promises you anything.</p>
<p>That such a plan must exist was shown by Paul Erdős and László Lovász in 1975. For more than thirty years nobody knew how to find it in general. Then Robin Moser came up with this in 2009, as a student, and a year later he and Gábor Tardos wrote down the simple proof.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>seat(guests, wishes) {
  toss a coin for each guest
  while some wish isn't fulfilled {
    take one of these wishes, any one
    toss again for all the guests in it
    check it and the wishes that share a guest with it
  }
  return who sits where
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here 20,000 guests are to be seated, with 10,000 wishes of seven points each. The line shows how many people still complain after each round. Then take the difficult party, with short wishes and many for each guest. What does the line look like there?</p>
'''
demo_js = ESC + r'''

function moRun() {
    const n = Math.floor(+document.getElementById('mon').value), m = Math.floor(+document.getElementById('mom').value), k = Math.floor(+document.getElementById('mok').value), out = document.getElementById('monote');
    if (!(k >= 2 && k <= 12 && n >= k && n <= 200000 && m >= 1 && m <= 200000)) { out.textContent = 'A wish needs 2 to 12 points, and at least as many guests as that. There can be up to 200,000 guests and wishes.'; return; }
    const F = randomFormula(n, m, k), d = dependencyDegree(n, F), trace = [], t0 = performance.now(), r = moserTardos(n, F, 200000, trace), ms = performance.now() - t0;
    const top = trace.reduce((a, b) => Math.max(a, b), 1), W = 440, H = 120, N = trace.length;
    let svg = '<svg viewBox="0 0 480 160" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    if (N) {
        const stepPts = Math.max(1, Math.floor(N / 600));
        let d = 'M30,' + (130 - H * trace[0] / top);
        for (let i = 0; i < N; i += stepPts) d += ' L' + (30 + W * i / Math.max(1, N - 1)).toFixed(1) + ',' + (130 - H * trace[i] / top).toFixed(1);
        svg += '<path d="' + d + '" fill="none" stroke="blue" stroke-width="2"/>';
    }
    svg += '<line x1="30" y1="130" x2="' + (30 + W) + '" y2="130" stroke="gray"/><text x="26" y="' + (130 - H + 4) + '" text-anchor="end" font-size="10" fill="gray">' + top + '</text><text x="26" y="134" text-anchor="end" font-size="10" fill="gray">0</text>' +
        '<text x="' + (30 + W / 2) + '" y="150" text-anchor="middle" font-size="13" fill="gray">rounds: ' + N.toLocaleString('en-US') + '</text></svg>';
    document.getElementById('mofig').innerHTML = svg;
    out.textContent = 'A wish has at most ' + d + ' neighbours. ' + (lllHolds(k, d) ? 'So the rule promises a plan' : 'That is more than the rule allows') + ' (' + (Math.E * (d + 1)).toFixed(1) + ' against ' + 2 ** k + '). ' +
        (r ? 'All ' + m.toLocaleString('en-US') + ' wishes are fulfilled after ' + r.steps.toLocaleString('en-US') + ' rounds. It took ' + ms.toFixed(0) + ' ms.' : 'After 200,000 rounds people were still complaining, so we gave up.');
}
'''
demo_html = r'''
<div id="demo">
  <label>guests <input id="mon" size="7" value="20000"/></label>
  <label>wishes <input id="mom" size="7" value="10000"/></label>
  <label>points in a wish <input id="mok" size="3" value="7"/></label>
  <button onClick="moRun()">Seat them</button>
  <button onClick="document.getElementById('mon').value = 1000; document.getElementById('mom').value = 4200; document.getElementById('mok').value = 3; moRun()">A difficult party</button>
  <div id="mofig"></div>
  <p id="monote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1667053.1667060">A Constructive Proof of the General Lovász Local Lemma</a> - Moser and Tardos (2010).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1536414.1536462">A Constructive Proof of the Lovász Local Lemma</a> - Moser (2009), the compression argument.</li>',
 '<li>Problems and Results on 3-Chromatic Hypergraphs and Some Related Questions - Erdős and Lovász (1975), in Infinite and Finite Sets, the Local Lemma.</li>',
]
page('moser-tardos/index.html', 'Moser-Tardos and the Local Lemma', body, 'cores/moser-tardos.js', demo_js, demo_html, 'moRun();', further)
