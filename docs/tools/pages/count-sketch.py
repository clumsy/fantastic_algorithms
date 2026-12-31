import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Millions of things rush past, clicks, words or goods at a till. You want to know how often each of them came. But there is only room for a few hundred counters, not for millions. So many things have to share one counter.</p>
<p>If everybody only adds, the counter soon shows far too much. But what if half of them add and the other half take away? Then most of it cancels out.</p>
<p>It is like a hundred people on a rope, and each pulls to the left or to the right as a coin decides. You don't feel the strength of a hundred people but only of about ten. And if your own team always pulls in the same direction, you still notice it.</p>
<p>Programs that follow the traffic in large networks count in this way, and some that train language models do too.</p>
<p>I like it because the mistakes work against each other here. Usually they add up.</p>

<h3 id="random-signs">One Counter for Three Fruits</h3>
<p>At a till, kiwi comes four times, apple six times and fig three times. All three share one counter. If everybody adds, it shows $13$, and for kiwi that is far too much.</p>
<p>Now each fruit gets a sign from a coin, plus or minus, and keeps it. <b>If you ask for kiwi, look at the counter and multiply by the sign of kiwi.</b> Then kiwi always counts in full. The other two may add or take away. There are four possibilities, and all are equally likely:</p>
<table class="steps">
<thead><tr><th>kiwi</th><th>apple</th><th>fig</th><th>reading</th></tr></thead>
<tbody>
<tr><td>4</td><td>+6</td><td>+3</td><td>13</td></tr>
<tr><td>4</td><td>+6</td><td>−3</td><td>7</td></tr>
<tr><td>4</td><td>−6</td><td>+3</td><td>1</td></tr>
<tr><td>4</td><td>−6</td><td>−3</td><td>−5</td></tr>
<tr><td></td><td></td><td><b>average</b></td><td class="result">4</td></tr>
</tbody>
</table>
<p>A single reading can be quite wrong. But on average it is exactly right, neither too large nor too small.</p>

<h3 id="count-sketch">Several Rows</h3>
<p>One counter isn't enough. So take a row of them. For each fruit <a href="../sha-256/index.html">hashing</a> decides which counter it belongs to, and its sign too. Then only a few share the same counter.</p>
<p>And take several such rows, each with its own counters and signs. If a fruit has bad luck in one row, it is hardly ever unlucky in all of them. Here are seven fruits in three rows:</p>
<img src="img/sketch.svg" alt="three rows with eight counters each; the counters of kiwi are blue and contain −3, 4 and 4 with their signs, so the rows say 3, 4 and 4 for kiwi"/>
<p>The rows say $3$, $4$ and $4$ for kiwi. Put them in order and take the one in the middle. That is $4$, and it is right. The middle one is better than the average, because one row that is far off can't spoil it.</p>

<h3 id="how-good">How Good Is It?</h3>
<p>I counted $20{,}000$ things, some very frequent and most of them rare, with only $5$ rows of $512$ counters. How far off is it on average, compared with the <a href="../count-min/index.html">sketch where everybody only adds</a>?</p>
<table class="steps">
<thead><tr><th></th><th>off by on average</th></tr></thead>
<tbody>
<tr><td>everybody adds</td><td>327</td></tr>
<tr><td>with signs</td><td class="result">102</td></tr>
</tbody>
</table>
<p>The most frequent one came $50{,}000$ times. For the frequent ones a mistake of a hundred means nothing. For something that came only twice, the reading is useless with both.</p>

<h3 id="squares">Something for Nothing</h3>
<p>Take the number on a counter and square it. On average you get kiwi times kiwi plus apple times apple plus fig times fig. The rest cancels out again. For our three fruits that is $16 + 36 + 9 = 61$.</p>
<p>What is that good for? This number is large if a few things come very often, and small if all come equally often. So in one glance you see whether something unusual is going on, for example if suddenly everybody wants the same page.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are several small tables that count:</p>
<ul>
<li><b>The numbers should be right on average, and some things are also taken away again.</b> Take this.</li>
<li><b>A number must never be too small.</b> Take the <a href="../count-min/index.html">sketch where everybody only adds</a>. It is only ever too large.</li>
<li><b>Only the ten most frequent matter.</b> See <a href="../space-saving/index.html">a notebook with a few lines</a>.</li>
<li><b>How many different things were there?</b> That is another question. See <a href="../hyperloglog/index.html">counting zeros</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The sign has to stay.</b> Kiwi must get the same sign every time. So don't throw a coin at the till but work it out from the name.</p>
<p><b>Twice as wide isn't twice as good.</b> For half the error you need four times as many counters. More rows only make it rarer that you are very wrong.</p>
<p><b>Negative numbers.</b> A thing that never came can have a reading of $-20$. Then say zero.</p>
<p><b>Two tables can be added.</b> If two tills use the same signs, add up their counters one by one. The result is as if there had been only one till.</p>
<p>Noga Alon, Yossi Matias and Mario Szegedy had the idea with the squares in 1996. The rows come from Moses Charikar, Kevin Chen and Martin Farach-Colton in 2002.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(thing, how_many) {
  for each row {
    c <- the counter of the thing in this row
    sign <- +1 or -1, worked out from its name
    counter[row][c] += sign * how_many
  }
}

how_often(thing) {
  for each row
    say sign * counter[row][c]
  return the one in the middle of what the rows say
}

sum_of_squares() {
  for each row
    say the sum of all its counters squared
  return the one in the middle
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here $20{,}000$ things are counted. The second comes half as often as the first, the third a third as often, and so on. Compare both sketches with the truth. Then make the rows narrower. For which things does it get bad first?</p>
'''
demo_js = ESC + r'''

function csRun() {
    const d = parseInt(document.getElementById('csd').value, 10), w = parseInt(document.getElementById('csw').value, 10);
    const m = 20000, top = 50000, counts = [];
    let N = 0, F2 = 0;
    for (let i = 1; i <= m; i++) { const c = Math.max(1, Math.round(top / i)); counts.push(['number ' + i, c]); N += c; F2 += c * c; }
    const cs = new CountSketch(d, w, 1 + Math.floor(Math.random() * 1e6));
    const cm = Array.from({ length: d }, () => new Float64Array(w));
    for (const [k, c] of counts) { cs.add(k, c); for (let i = 0; i < d; i++) cm[i][cs.cell(i, k)[0]] += c; }
    const cmEst = k => Math.min(...cm.map((row, i) => row[cs.cell(i, k)[0]]));
    const show = [1, 2, 5, 10, 100, 1000, 5000, 20000];
    let rows = '', errCS = 0, errCM = 0;
    for (const [k, c] of counts) { errCS += Math.abs(cs.estimate(k) - c); errCM += Math.abs(cmEst(k) - c); }
    for (const i of show) { const [k, c] = counts[i - 1], a = cs.estimate(k), b = cmEst(k); rows += '<tr><td>' + k + '</td><td>' + c.toLocaleString() + '</td><td>' + a.toLocaleString() + '</td><td>' + b.toLocaleString() + '</td></tr>'; }
    const f2 = cs.secondMoment();
    document.getElementById('csout').innerHTML = '<p>' + m.toLocaleString('en-US') + ' different things came ' + N.toLocaleString('en-US') + ' times in all. There are ' + d + ' rows with ' + w + ' counters.</p>' +
        '<table class="trace"><tr><th>thing</th><th>in truth</th><th>with signs</th><th>everybody adds</th></tr>' + rows + '</table>' +
        '<p>On average it is off by ' + (errCS / m).toFixed(0) + ' with signs, and by ' + (errCM / m).toFixed(0) + ' if everybody adds.</p>' +
        '<p>The sum of all squares comes out ' + Math.abs(100 * (f2 / F2 - 1)).toFixed(1) + ' percent too ' + (f2 > F2 ? 'large' : 'small') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>rows <select id="csd"><option>3</option><option selected>5</option><option>7</option></select></label>
  <label>counters in a row <select id="csw"><option>128</option><option selected>512</option><option>2048</option></select></label>
  <button onClick="csRun()">Count again</button>
  <div id="csout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1006/jcss.1997.1545">The Space Complexity of Approximating the Frequency Moments</a> - Alon, Matias and Szegedy (1999), the tug-of-war sketch.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0304-3975(03)00400-6">Finding Frequent Items in Data Streams</a> - Charikar, Chen and Farach-Colton (2004), Count Sketch.</li>',
]
page('count-sketch/index.html', 'AMS and Count Sketch', body, 'cores/count-sketch.js', demo_js, demo_html, 'csRun();', further)
