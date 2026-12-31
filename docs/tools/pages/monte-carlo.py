import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How much of a map is water? Close your eyes and throw $100$ darts at it. If $30$ of them land in water, it is about $30\%$, and you are
almost certainly not off by more than $10\%$. With $10{,}000$ darts it is $1\%$. A hundred times the work makes it ten times as exact.</p>
<p>This is called the Monte Carlo method, after the casino. You try something at random, many times, and take the average. It works when a
formula is hard to find and trying is easy. Will the queue get too long? How often does this move win? What does the insurance have to pay in
a bad year?</p>
<p>Stanislaw Ulam thought of it in 1946, when he was ill and played patience. He wanted to know how often a game comes out. Counting all the
cases was hopeless, but he could play a hundred games and count.</p>
<p>I like it because you know in advance how much work an answer will cost.</p>

<h3 id="a-hundred-darts">How Many Darts?</h3>
<p>There is a rule that you can do in your head. Divide $1$ by the root of the number of darts:</p>
<table class="steps">
<thead><tr><th>darts</th><th>root</th><th>off by at most</th></tr></thead>
<tbody>
<tr><td>100</td><td>10</td><td>10 %</td></tr>
<tr><td>400</td><td>20</td><td>5 %</td></tr>
<tr><td>2,500</td><td>50</td><td>2 %</td></tr>
<tr><td>10,000</td><td>100</td><td>1 %</td></tr>
<tr><td>1,000,000</td><td>1,000</td><td>0.1 %</td></tr>
</tbody>
</table>
<p>"At most" means in $95$ of $100$ tries. Now and then you are unlucky.</p>
<p><b>You know this rule from the news.</b> Polls ask about $1{,}000$ people, and the root of that is about $32$. That is why they say "give or
take three per cent". It doesn't matter whether the country has one million people or a hundred.</p>
<p><b>Half the error costs four times the work.</b> From $10\%$ to $5\%$ you need $400$ darts and not $200$. So decide first how exact it has to
be.</p>

<h3 id="try-it-with-dice">Try It with Dice</h3>
<p>Throw two dice. How often do they show $10$ or more? Here you can count. It is $6$ of the $36$ pairs, or $16.67\%$. So you can check whether
trying works. This is one run of a program:</p>
<table class="steps">
<thead><tr><th>throws</th><th>result</th><th>off by</th><th>rule</th></tr></thead>
<tbody>
<tr><td>10</td><td>10 %</td><td>6.7</td><td>32</td></tr>
<tr><td>100</td><td>18 %</td><td>1.3</td><td>10</td></tr>
<tr><td>1,000</td><td>18.5 %</td><td>1.8</td><td>3.2</td></tr>
<tr><td>10,000</td><td>16.48 %</td><td>0.19</td><td>1</td></tr>
<tr><td>100,000</td><td>16.73 %</td><td>0.06</td><td>0.32</td></tr>
<tr><td>1,000,000</td><td>16.70 %</td><td>0.03</td><td>0.1</td></tr>
</tbody>
</table>
<p>It doesn't get better with every step. From $100$ to $1{,}000$ throws it even got worse. But in this run it never was further off than the rule says.</p>
<p><b>Now make it harder.</b> Take seven dice, count only the best three, and throw every $1$ again. The formula is a nightmare. In the program you
change one line. This is what the method is for.</p>
<p>Here is another one. Of $23$ people, how often do two have the same birthday? In $100{,}000$ tries it was $50.8\%$. The exact answer is
$50.7\%$.</p>

<h3 id="why-the-root">Why the Root?</h3>
<p>Every dart is a little wrong. It says "all water" or "no water". But some are wrong in one direction and some in the other, and that partly
cancels out. How much is left?</p>
<p><b>Toss a coin and walk.</b> For heads take a step forward, and for tails a step back. After two tosses you are at $2$, $0$, $0$ or $-2$. The
squares are $4, 0, 0, 4$, and their average is $2$. After three tosses it is $3$, and after $100$ it is $100$. So after $100$ steps you are
about $10$ away from the start, and not $100$.</p>
<p>For the average you divide by the number of steps. $10$ divided by $100$ is a tenth, and that is $1$ divided by the root.</p>
<p>In the picture darts are thrown at a square with a quarter of a circle in it. The share of the hits, times $4$, is an estimate of $\pi$. There are
five runs, and the blue funnel is the rule:</p>
<img src="img/funnel.svg" alt="five running estimates of pi from random points, from 10 to 100,000 points on a log scale, inside a shaded funnel that narrows tenfold for every hundredfold increase in points" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The green run has bad luck at the start and stays outside for a long time. Even so, in the end all five are close together.</p>

<h3 id="the-mean-and-its-error">When It Isn't Yes or No</h3>
<p>You measured four times how long a program runs, and got $4$, $6$, $5$ and $9$ seconds. The average is $6$. How far can you trust it?</p>
<p><b>First see how much the values differ.</b> They are $2, 0, 1$ and $3$ away from $6$. Square these and add them up, which makes $14$. Divide by $3$, one less than
the number of values, and take the root. That is $2.2$, the standard deviation.</p>
<p><b>Then divide by the root of the number of values.</b> $2.2$ divided by $2$ is $1.1$. Take twice that for $95$ of $100$ cases. So the program takes
$6$ seconds, give or take $2.2$. That says very little yet, and with only four values even this is too optimistic. Take $30$ or more. With $400$ runs
it would be ten times as exact.</p>
<p>In general $n$ values with the standard deviation $\sigma$ have an average that is off by about
$$\frac{\sigma}{\sqrt n}.$$
For yes or no $\sigma$ is never more than $\frac{1}{2}$, and twice that gives the rule from above. <a href="../welford/index.html">Welford's
Algorithm</a> finds the average and $\sigma$ while the values come in, without storing them.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>You can find $\pi$ with a wooden floor and needles. Drop needles that are as long as the boards are wide. How often does one lie across a
crack? The Comte de Buffon found that it is $2/\pi$ of the time. So divide twice the number of needles by the number of those that cross:</p>
<img src="img/buffon.svg" alt="forty needles on a floor of five boards: the 25 that cross a crack are red and the 15 that do not are blue; 2 times 40 over 25 is 3.20, and 100,000 simulated drops give 3.136" style="display: block; width: 85%; margin: 2em auto;"/>
<p>With $40$ needles you get $3.20$, and with $100{,}000$ it is $3.136$, two correct digits.</p>
<p><b>Too good to be true.</b> In 1901 Mario Lazzarini reported $3.1415929$ after $3{,}408$ needles. That is right to six places. By the rule that is
far too exact for so few. Either he stopped at a lucky moment, or he never dropped them all. So decide on the number before you start.
<a href="../confidence-sequences/index.html">Confidence Sequences</a> are for those who want to look all the time.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Take it when trying is cheap and the exact answer is out of reach:</p>
<ul>
<li><b>Many things at once.</b> A model with ten unknowns and ten values for each has ten billion cases. Darts don't care about that. $10{,}000$ of
them give you $1\%$ here too.</li>
<li><b>Games.</b> Is this a good move? Play the game to the end at random a few hundred times, and count how often you win.
<a href="../monte-carlo-tree-search/index.html">Monte Carlo Tree Search</a> does this.</li>
<li><b>Huge data.</b> Look at $10{,}000$ rows of a table and not at a billion. <a href="../minhash/index.html">MinHash and LSH</a> and
<a href="../hyperloglog/index.html">HyperLogLog</a> use the same rule to say how exact they are.</li>
</ul>

<h3 id="beating-one-over-root-n">The Same Answer with Fewer Tries</h3>
<p>You can't get rid of the root. But you can make the values differ less.</p>
<p><b>Take pairs that balance each other.</b> What is the average of $e^x$ between $0$ and $1$? It is $1.718$. A single random $x$ gives anything from
$1$ to $2.72$. Now take $0.2$ and also $1 - 0.2 = 0.8$. They give $1.22$ and $2.23$, and the average is $1.72$. One is too small, and so the
other is too large. For this you need only a thirtieth of the tries.</p>
<p><b>Use what you know already.</b> The average of $1 + x$ is $1.5$, and $e^x$ looks much the same. So let the darts find only the difference between
the two. That takes a sixtieth.</p>
<p><b>Look where it happens.</b> Something happens once in $30{,}000$ cases. Then $10{,}000$ tries will probably show nothing. So make it happen more
often on purpose, and count every hit as less. That got within $2\%$ with the same $10{,}000$ tries. It is called importance sampling.</p>
<p><b>Spread the darts evenly.</b> Random darts leave holes. <a href="../low-discrepancy/index.html">Low-Discrepancy Sequences</a> don't.</p>

<h3 id="when-it-fails">When It Fails</h3>
<p><b>One value outweighs all the others.</b> A lottery pays a million once in a million tickets. On average a ticket is worth $1$. Try $1{,}000$ tickets,
and you will almost certainly find that it is worth nothing. Your values don't differ at all, so the rule even says that you are exact. File sizes
and incomes are a little like this. Look for the rare large ones separately.</p>
<p><b>The average doesn't exist.</b> There are quantities with such wild values that the average never settles, such as those of the Cauchy
distribution. A thousand of them are no better than one.</p>
<p><b>The tries aren't independent.</b> Ask ten people in one family, and you haven't asked ten people. The same goes for the steps of a
<a href="../metropolis-hastings/index.html">Metropolis-Hastings</a> walk, where each one is close to the last.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># try n times; the average, and how far it may be off
estimate(try_once, n) {
  mean <- 0
  squares <- 0
  for k in 1..n {
    x <- try_once()
    d <- x - mean
    mean <- mean + d / k
    squares <- squares + d * (x - mean)
  }
  spread <- sqrt(squares / (n - 1))
  return mean, 2 * spread / sqrt(n)
}

two_dice() = 1 if die() + die() >= 10, otherwise 0
</code></pre>

<h3 id="demo">Demo</h3>
<p>Throw darts at the square, and see how exact $\pi$ gets. Then check the promise of $95$ in $100$, and
compare the ways to get by with fewer tries.</p>
'''
demo_js = ESC + r'''

let mcSeed = 1;
function mcPi() {
    const n = Math.max(10, Math.min(1e7, Math.floor(+document.getElementById('mcn').value) || 10)), rng = makeRng(mcSeed++), W = 260;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="' + W + '" height="' + W + '" fill="none" stroke="gray"/>';
    let mean = 0, m2 = 0;
    for (let k = 1; k <= n; k++) {
        const x = rng(), y = rng(), v = x * x + y * y <= 1 ? 4 : 0, d = v - mean; mean += d / k; m2 += d * (v - mean);
        if (k <= 3000) svg += '<circle cx="' + (x * W).toFixed(1) + '" cy="' + ((1 - y) * W).toFixed(1) + '" r="1.3" fill="' + (v ? 'blue' : 'red') + '" fill-opacity="0.6"/>';
    }
    const se = Math.sqrt(m2 / (n - 1)) / Math.sqrt(n);
    document.getElementById('mcfig').innerHTML = svg + '<path d="M0,0 A' + W + ',' + W + ' 0 0 1 ' + W + ',' + W + '" fill="none" stroke="blue" stroke-width="1.5"/></svg>';
    document.getElementById('mcout').textContent = n.toLocaleString('en-US') + ' darts' + (n > 3000 ? ' (3,000 drawn)' : '') + ': π ≈ ' + mean.toFixed(5) + ' ± ' + (1.96 * se).toFixed(5) + '. It is off by ' + Math.abs(mean - Math.PI).toFixed(5) + (Math.abs(mean - Math.PI) <= 1.96 * se ? ', which is within that.' : ', which is more. That happens in 5 of 100 tries.');
}
function mcCover() {
    const runs = 1000, n = Math.max(5, Math.min(5000, Math.floor(+document.getElementById('mccn').value) || 5));
    let hit = 0;
    for (let t = 0; t < runs; t++) { const e = estimate(integralSample(x => x * x), n, makeRng(mcSeed++)); if (e.lo <= 1 / 3 && 1 / 3 <= e.hi) hit++; }
    document.getElementById('mccout').textContent = 'The average of x² between 0 and 1 is 1/3. It was estimated ' + runs.toLocaleString('en-US') + ' times, from ' + n + ' tries each. The right value was within the promised distance in ' + (hit / 10).toFixed(1) + '% of them.';
}
function mcReduce() {
    const n = 10000, f = Math.exp, truth = Math.E - 1, seed = mcSeed++;
    const plain = estimate(integralSample(f), n, makeRng(seed)), anti = estimate(antitheticSample(f), n / 2, makeRng(seed)), cv = controlVariate(f, u => 1 + u, 1.5, n, makeRng(seed));
    const line = (name, e) => name + ': ' + e.mean.toFixed(6) + ' ± ' + (1.96 * e.se).toFixed(6) + ', off by ' + Math.abs(e.mean - truth).toFixed(6);
    document.getElementById('mcrout').innerHTML = 'The average of eˣ between 0 and 1, from ' + n.toLocaleString('en-US') + ' values each.<br/>' + [line('at random', plain), line('in pairs', anti), line('with the help of 1 + x', cv)].join('<br/>') + '<br/>The right value is ' + truth.toFixed(6) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>darts <input id="mcn" size="8" value="10000"/></label>
  <button onClick="mcPi()">Throw</button>
  <div id="mcfig"></div>
  <p id="mcout"></p>
  <label>tries <input id="mccn" size="5" value="50"/></label>
  <button onClick="mcCover()">Is it 95 in 100?</button>
  <p id="mccout"></p>
  <button onClick="mcReduce()">Fewer tries</button>
  <p id="mcrout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1949.10483310">The Monte Carlo Method</a> - Metropolis and Ulam (1949), Journal of the American Statistical Association.</li>',
 '<li>Monte Carlo Theory, Methods and Examples - Owen (2013), online book, chapters 2 and 8 to 10, error estimates and variance reduction.</li>',
]
page('monte-carlo/index.html', 'Monte Carlo Estimation and the 1/√n Law', body, 'cores/monte-carlo.js', demo_js, demo_html, 'mcPi(); mcReduce();', further)
