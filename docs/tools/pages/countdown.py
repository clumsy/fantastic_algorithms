import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have the numbers $25, 50, 75, 100, 3$ and $6$. Make $952$ out of them. You may add, take away, multiply and divide, and use each number once at most. Your thirty seconds begin now.</p>
<p>That is a round from a British television show, which has been running for more than forty years. In 1997 a man really did find a way to $952$. He went over $23{,}800$ and left the presenter speechless.</p>
<p>A computer needs a few thousandths of a second for it. It isn't clever at all. It just tries out everything. But there are more than thirty million ways to calculate, so it has to be a little bit clever after all.</p>
<p>I like it because the program stops thinking about sums and only thinks about groups of numbers. Then the whole thing suddenly gets small.</p>

<h3 id="subsets-not-expressions">Two, Three and Five</h3>
<p>Let us begin with three numbers. What can you make from $2$, $3$ and $5$ if you have to use all of them?</p>
<p>Whatever you calculate, at the end two parts are put together. Each part comes from its own numbers. So first find out what the small groups can make. From $2$ and $3$ you get $5$, $6$ and $1$. Then put the groups together:</p>
<table class="steps words">
<thead><tr><th>group</th><th>what you can make</th></tr></thead>
<tbody>
<tr><td>2 and 3</td><td>1, 5, 6</td></tr>
<tr><td>2 and 5</td><td>3, 7, 10</td></tr>
<tr><td>3 and 5</td><td>2, 8, 15</td></tr>
<tr><td>all three</td><td>1, 4, 5, 6, 7, 9, 10, 11, 13, 16, 17, <b>21</b>, 25, 30</td></tr>
</tbody>
</table>
<p>The $21$, for example, comes from the second row. The group $2$ and $5$ makes $7$, and with the $3$ you get $7 \cdot 3$. You can also write $2 \cdot 3 + 5 \cdot 3$, but that would need the $3$ twice.</p>
<p>Now the important point. The $6$ can be made as $2 \cdot 3$ and also as $3 \cdot 2$. The more numbers there are, the more ways lead to the same result. <b>Note each result only once for each group.</b> What you can do with a $6$ later doesn't depend on how you got it.</p>

<h3 id="six-numbers">Six Numbers</h3>
<p>With six numbers you go on in the same way. First all groups of two, then of three, up to all six. Each group is split into two parts in every way, and both parts are finished already.</p>
<p>There are $63$ groups. For the game above, $36{,}624$ pairs of results were put together, and that is all. All six numbers together make $17{,}465$ different results. One of them is the $952$:</p>
<img src="img/solution.svg" alt="how 952 is made; 75 times 6 is 450, divided by 50 is 9; 100 plus 3 is 103; 9 times 103 is 927, plus 25 is 952"/>
<p>The numbers never get larger than a thousand here. That is much easier than what the man on television did.</p>

<h3 id="pruning">What You Needn't Try</h3>
<p>The rules of the game help. All results in between have to be whole numbers greater than zero:</p>
<ul>
<li>Take away only the smaller from the larger. $3 - 7$ is not allowed.</li>
<li>Divide only if it comes out even. $7 : 2$ is not allowed.</li>
<li>Multiplying or dividing by $1$ changes nothing. Leave it out.</li>
<li>$2 + 3$ and $3 + 2$ are the same. So look at each pair of parts only once.</li>
</ul>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The idea with the groups is good for much more than for a game:</p>
<ul>
<li><b>A few things, and two finished parts are put together at the end.</b> Take this. Databases choose in this way which tables to join first.</li>
<li><b>You only add, and there are up to forty numbers.</b> See <a href="../meet-in-the-middle/index.html">two halves meet</a>.</li>
<li><b>Only the last place matters, not two parts.</b> Then one number after the other is enough. See <a href="../held-karp/index.html">the courier with her parcels</a>.</li>
<li><b>The numbers have to stay in their order,</b> and you only put brackets. Then there are far fewer groups, only neighbours. See <a href="../dynamic-programming/index.html">tables of small answers</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The same number, but another group.</b> $75$ is on the table, and $25 \cdot 3$ is $75$ too. These are two different things. In the second case the $25$ and the $3$ are gone.</p>
<p><b>You needn't use all numbers.</b> So at the end look at all groups, not only at the largest.</p>
<p><b>Remember how you got there.</b> With each result store one way to it. Otherwise you know that $952$ can be made, but not how.</p>
<p><b>It grows fast.</b> With one number more there are three times as many ways to split, and many more results. Seven numbers are fine, ten are too many.</p>
<p>The computer scientist Graham Hutton made the game famous among programmers in 2002.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>reach(numbers, target) {
  for each number: its own group can make just that
  for each group G of 2 or more, small ones first
    for each way to split G into parts A and B
      for each a from A and each b from B {
        note a + b and a * b for G
        note the larger less the smaller, if not 0
        note a / b or b / a, if it comes out even
      }
  return the result closest to the target
         in any of the groups
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in up to seven numbers and a target. Or let the page deal, two large numbers and four small ones, as on television. Think for half a minute before you look. Then try $2, 3, 5$ and $22$. How close can you get?</p>
'''
demo_js = ESC + r'''

function cdRun() {
    const nums = document.getElementById('cdn').value.split(/[\s,]+/).filter(Boolean).map(Number), target = Number(document.getElementById('cdt').value), out = document.getElementById('cdout');
    if (!nums.length || nums.length > 7 || nums.some(x => !Number.isInteger(x) || x < 1) || !Number.isInteger(target)) { out.innerHTML = '<p>Type in one to seven whole numbers from 1 on, and a whole number as the target.</p>'; return; }
    const st = { pairs: 0 }, t = performance.now(), r = countdown(nums, target, st), ms = performance.now() - t;
    const d = Math.abs(r.value - target);
    out.innerHTML = '<p style="font-size: 1.2em;">' + escapeHtml(r.expr) + ' = <b>' + r.value + '</b>' + (d ? ', that is ' + d + ' off' : '') + '</p><p>' + (d ? 'The target can’t be made exactly, and nothing is closer. ' : '') + 'All groups together have ' + r.distinct.toLocaleString('en-US') + ' results. For that ' + st.pairs.toLocaleString('en-US') + ' pairs were put together, in ' + ms.toFixed(1) + ' thousandths of a second.</p>';
}
function cdDeal() {
    const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const big = shuffle([25, 50, 75, 100]).slice(0, 2), small = shuffle(Array.from({ length: 20 }, (_, i) => 1 + (i >> 1))).slice(0, 4);
    document.getElementById('cdn').value = big.concat(small).join(' ');
    document.getElementById('cdt').value = 100 + Math.floor(Math.random() * 900);
    cdRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input type="text" id="cdn" value="25 50 75 100 3 6" size="22" oninput="cdRun()" /></label>
  <label>target <input type="number" id="cdt" value="952" style="width: 5em;" oninput="cdRun()" /></label>
  <button onClick="cdDeal()">Deal a game</button>
  <div id="cdout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/S0956796801004300">The Countdown Problem</a> - Hutton (2002), an exhaustive search derived step by step.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Countdown_(game_show)">Countdown (game show)</a> - Wikipedia, with the rules of the numbers round.</li>',
 '<li><a href="../meet-in-the-middle/index.html">Meet in the Middle</a> - another exhaustive search over subsets, made fast by combining halves.</li>',
 '<li><a href="../held-karp/index.html">Held-Karp</a> - dynamic programming over subsets for the travelling salesman.</li>',
]
page('countdown/index.html', 'Countdown Numbers Game', body, 'cores/countdown.js', demo_js, demo_html, 'cdRun();', further)
