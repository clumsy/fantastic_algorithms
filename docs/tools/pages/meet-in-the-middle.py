import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Your bank statement says that you paid 59 euros. You have a handful of receipts, and some of them together must make just that. Which ones?</p>
<p>With six receipts you can try it out. There are 64 ways to pick some of them. But with every further receipt there are twice as many. With 40 receipts it is a million million, and even a computer is busy with that for a long time.</p>
<p>The way out is surprisingly simple. <b>Make two piles.</b> Twenty receipts on the left, twenty on the right. For each pile there are only a million ways. Then you only have to find one from the left and one from the right that fit together.</p>
<p>You can use it for many things. To pack a suitcase as full as it is allowed to be, to solve a puzzle from the beginning and from the end at once, or to break a code.</p>
<p>I like it because all you do is cut something in half, and a long wait becomes a second.</p>

<h3 id="two-halves">Six Receipts</h3>
<p>The receipts are for 14, 9, 21, 6, 17 and 30 euros. We put 14, 9 and 21 on the left and 6, 17 and 30 on the right. Now write down for each pile <b>all sums</b> that you can make with it, and sort them:</p>
<table class="steps">
<tbody>
<tr><td>left</td><td>0</td><td>9</td><td>14</td><td>21</td><td class="result">23</td><td>30</td><td>35</td><td>44</td></tr>
<tr><td>right</td><td>0</td><td>6</td><td>17</td><td>23</td><td>30</td><td class="result">36</td><td>47</td><td>53</td></tr>
</tbody>
</table>
<p>Go through the left row. For each sum you know at once what is still missing to 59. Then you only have to look whether this number is in the right row:</p>
<table class="steps">
<thead><tr><th>from the left</th><th>still missing</th><th>on the right?</th></tr></thead>
<tbody>
<tr><td>0</td><td>59</td><td>no</td></tr>
<tr><td>9</td><td>50</td><td>no</td></tr>
<tr><td>14</td><td>45</td><td>no</td></tr>
<tr><td>21</td><td>38</td><td>no</td></tr>
<tr><td>23</td><td>36</td><td class="result">yes</td></tr>
</tbody>
</table>
<p>23 is 14 and 9, and 36 is 6 and 30. So it was the receipts for 14, 9, 6 and 30.</p>
<img src="img/halves.svg" alt="the sums of the left pile in one row and those of the right pile in another; a blue line joins 23 on the left with 36 on the right, and together they make 59"/>

<h3 id="why-it-is-so-much-faster">Why Is It So Much Faster?</h3>
<p>We wrote down $8 + 8 = 16$ sums in place of $64$. That doesn't look like a great saving. But see how it goes on:</p>
<table class="steps">
<thead><tr><th>receipts</th><th>all ways</th><th>two piles</th></tr></thead>
<tbody>
<tr><td>6</td><td>64</td><td>16</td></tr>
<tr><td>20</td><td>about a million</td><td>2,048</td></tr>
<tr><td>40</td><td>about a million million</td><td class="result">about 2 million</td></tr>
</tbody>
</table>
<p>Looking up is quick, because the right row is sorted. You open it in the middle, see whether your number comes before or after, and so on. For a million numbers that is <a href="../binary-search/index.html">twenty looks</a>. In my browser 40 receipts take about half a second.</p>

<h3 id="variants">As Close as Possible</h3>
<p>Often it needn't fit exactly. You have a gift voucher for 59 euros and want to use up as much of it as you can, but not go over.</p>
<p>Sort both rows. Put one finger on the smallest number on the left and another on the largest on the right. If the two together are too much, move the right finger one place down. If not, remember the sum and move the left finger one place up. So each finger goes along its row only once, and you have seen the best pair.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many there are and how large the numbers are:</p>
<ul>
<li><b>Up to about 25 receipts.</b> Simply try all of them.</li>
<li><b>25 to about 45, with large numbers.</b> Take this.</li>
<li><b>Many receipts, but small whole numbers.</b> Then write down for each amount from 1 to 59 whether you can make it. That is <a href="../dynamic-programming/index.html">a table</a>, and it is quicker still.</li>
<li><b>A path from a start to a goal, as with a puzzle.</b> Search from both ends at once until the two searches meet. It is the same idea.</li>
<li><b>Hundreds of receipts and huge numbers.</b> Then nobody knows a way that is always quick.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It takes room.</b> The sums have to be stored. With 40 receipts that is a few megabytes, with 60 it is more than a thousand times as many. Then there isn't enough memory, though there would be enough time.</p>
<p><b>Don't forget the empty pile.</b> Perhaps all the receipts you need are on the left. So 0 belongs in both rows.</p>
<p><b>Remember which receipts belong to a sum.</b> Otherwise you know at the end that it works, but not how. One small number for each sum is enough.</p>
<p><b>Encrypting twice hardly helps.</b> Someone who knows a text and its code encrypts from the front with all first keys and decrypts from the back with all second ones. The two lists meet in the middle. That is why people used three rounds and not two.</p>
<p>Ellis Horowitz and Sartaj Sahni described it for sums in 1974. The trick with the codes is from Whitfield Diffie and Martin Hellman, who published it three years later.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find(receipts, amount) {
  put half of them on the left, half on the right
  L <- all sums of the left pile        # with 0
  R <- all sums of the right pile, sorted
  for each s in L {
    if amount - s is in R          # look it up
      return the receipts of s and of amount - s
  }
  return "it can't be done"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Look for the 59 euros, and then for another amount. Can you find one that can't be made? The second button takes 40 receipts with huge numbers. How many sums have to be written down for that?</p>
'''
demo_js = ESC + r'''

function mmGrowth() {
    growthChart(document.getElementById('mmgrowth'), { sizes: [16, 24, 32],
        make: n => ({ xs: Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 1e9)), target: -1 }),
        methods: [{ name: 'two piles', run: x => subsetSumMITM(x.xs, x.target) === null, order: n => Math.pow(2, n / 2) * n },
                  { name: 'try all ways', run: x => { const n = x.xs.length; let s = 0, found = s === x.target; for (let g = 1; g < 2 ** n; g++) { const b = 31 - Math.clz32(g & -g); s += (((g ^ (g >> 1)) >> b) & 1) ? x.xs[b] : -x.xs[b]; if (s === x.target) found = true; } return !found; }, order: n => Math.pow(2, n) }],
        same: (a, b) => a === b });
}

function mmRunSS() {
    const xs = document.getElementById('mmx').value.split(/[\s,]+/).filter(Boolean).map(Number), target = Number(document.getElementById('mmt').value), out = document.getElementById('mmout2');
    if (xs.length > 46 || xs.some(x => !Number.isInteger(x)) || !Number.isInteger(target)) { out.innerHTML = '<p>Type in up to 46 whole numbers, and a whole number for the amount.</p>'; return; }
    const st = { listed: 0 }, t = performance.now(), r = subsetSumMITM(xs, target, st), ms = performance.now() - t;
    out.innerHTML = '<p>' + (r ? '<b>Found.</b> ' + (r.map(i => xs[i]).join(' + ') || 'Nothing') + ' = ' + target : '<b>It can’t be done.</b> Nothing makes ' + target) + '. For that ' + st.listed.toLocaleString() + ' sums were written down. There are ' + (2 ** xs.length).toLocaleString() + ' ways to choose. It took ' + ms.toFixed(0) + ' ms.' +
        (xs.every(x => x >= 0) && xs.length <= 40 ? (r ? '' : ' The closest without going over is ' + closestSubsetSum(xs, target) + '.') : '') + '</p>';
}
function mmRandom() {
    const xs = Array.from({ length: 40 }, () => 1 + Math.floor(Math.random() * 1e9));
    document.getElementById('mmx').value = xs.join(' ');
    document.getElementById('mmt').value = xs.filter(() => Math.random() < 0.5).reduce((s, x) => s + x, 0);
    mmRunSS();
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <textarea id="mmx" rows="2" cols="50" style="max-width: 100%;" aria-label="the receipts">14 9 21 6 17 30</textarea><br/>
  <label>amount <input type="text" id="mmt" value="59" size="14" /></label>
  <button onClick="mmRunSS()">Search</button>
  <button onClick="mmRandom()">40 receipts</button>
  <div id="mmout2"></div>
  <p>Here both look for an amount that can't be made with $n$ receipts, so they have to try everything.</p>
  <div id="mmgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321812.321823">Computing Partitions with Applications to the Knapsack Problem</a> - Horowitz and Sahni (1974), the split.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0210033">A T = O(2<sup>n/2</sup>), S = O(2<sup>n/4</sup>) Algorithm for Certain NP-Complete Problems</a> - Schroeppel and Shamir (1981), the same time in less space.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Subset_sum_problem">Subset sum problem</a> - Wikipedia.</li>',
]
page('meet-in-the-middle/index.html', 'Meet in the Middle', body, 'cores/meet-in-the-middle.js', demo_js, demo_html, 'mmRunSS(); mmGrowth();', further)
