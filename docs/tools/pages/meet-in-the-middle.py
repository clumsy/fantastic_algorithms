import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have $40$ receipts, and some of them should add up to exactly the
amount on your bank statement. Which ones? There are a trillion ways to
choose. But put the receipts in two piles of twenty, and each pile has
only a million.</p>
<p>This is meet in the middle, a way to search an exponential space in
roughly its square root. The problem is subset sum: is there a subset of
$n$ numbers that adds up to a target? Trying them all takes $2^n$ steps.
Matching the subset sums of one half against those of the other takes
about $2^{n/2}$. Horowitz and Sahni
introduced it in 1974. The same trick breaks double encryption, which is
why triple DES has three keys, and solves puzzle searches from both ends.
I'm fond of it because the exponent is halved by sorting.</p>

<h3 id="two-halves">Two Halves</h3>
<p>A subset of all the numbers is a subset of the left half together
with a subset of the right half, and its sum is the sum of the two
parts. List the $2^{n/2}$ subset sums of each half and sort one list.
For each left sum $s$, a matching right sum must equal the target minus
$s$, which binary search finds in $O(n)$ steps:</p>
<img src="img/halves.svg" alt="subset sums of the halves of 8, 3, 11, 6, 2, 9; the sums 8 and 17 add up to the target 25" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Here $8$ from the left half and $17 = 6 + 2 + 9$ from the right make
the target $25$. Listing $2 \times 8$ sums replaced checking $64$
subsets. With $40$ numbers up to $10^9$, the demo's code listed
$2{,}097{,}152$ sums instead of $2^{40} \approx 1.1 \times 10^{12}$
subsets, and answered in about half a second in Node.</p>

<h3 id="variants">Variants</h3>
<p>Sorting both lists turns other questions into a two-pointer sweep:
the subset sum closest to the target without going over, for example,
which is the 0/1 knapsack with equal weights and values. The space,
$2^{n/2}$ sums, is the limit in practice; Schroeppel and Shamir showed
how to bring it down to $2^{n/4}$ while keeping the time. When the
numbers are small integers, a table over sums, as in
<a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a>, is faster still.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>subset_sum(xs, target) {
  split xs into halves A and B
  SA <- all subset sums of A; SB <- all subset sums of B, sorted
  for s in SA {
    if binary search finds target - s in SB then return yes
  }
  return no
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter numbers and a target, or draw $40$ random large
numbers with a target that has a solution.</p>
'''
demo_js = ESC + r'''

function mmGrowth() {
    growthChart(document.getElementById('mmgrowth'), { sizes: [16, 24, 32],
        make: n => ({ xs: Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 1e9)), target: -1 }),
        methods: [{ name: 'meet in the middle', run: x => subsetSumMITM(x.xs, x.target) === null, order: n => Math.pow(2, n / 2) * n },
                  { name: 'every subset', run: x => { const n = x.xs.length; let s = 0, found = s === x.target; for (let g = 1; g < 2 ** n; g++) { const b = 31 - Math.clz32(g & -g); s += (((g ^ (g >> 1)) >> b) & 1) ? x.xs[b] : -x.xs[b]; if (s === x.target) found = true; } return !found; }, order: n => Math.pow(2, n) }],
        same: (a, b) => a === b });
}

function mmRunSS() {
    const xs = document.getElementById('mmx').value.split(/[\s,]+/).filter(Boolean).map(Number), target = Number(document.getElementById('mmt').value), out = document.getElementById('mmout2');
    if (xs.length > 46 || xs.some(x => !Number.isInteger(x)) || !Number.isInteger(target)) { out.innerHTML = '<p>enter up to 46 integers and an integer target</p>'; return; }
    const st = { listed: 0 }, t = performance.now(), r = subsetSumMITM(xs, target, st), ms = performance.now() - t;
    out.innerHTML = '<p>' + (r ? '<b>Yes</b>: ' + r.map(i => xs[i]).join(' + ') + ' = ' + target : '<b>No subset</b> sums to ' + target) + '. ' + st.listed.toLocaleString() + ' half sums listed instead of ' + (2 ** xs.length).toLocaleString() + ' subsets; ' + ms.toFixed(0) + ' ms.' +
        (xs.every(x => x >= 0) && xs.length <= 40 ? ' Closest sum not above the target: ' + closestSubsetSum(xs, target) + '.' : '') + '</p>';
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
  <textarea id="mmx" rows="2" cols="60">8 3 11 6 2 9</textarea><br/>
  <label>target <input type="text" id="mmt" value="25" size="14" /></label>
  <button onClick="mmRunSS()">Search</button>
  <button onClick="mmRandom()">40 random numbers</button>
  <div id="mmout2"></div>
  <p>The growth chart times both methods on n random numbers and an unreachable target, so both methods must search everything; the brute force walks all $2^n$ subsets in Gray-code order, one addition each.</p>
  <div id="mmgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321812.321823">Computing Partitions with Applications to the Knapsack Problem</a> - Horowitz and Sahni (1974), the split.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0210033">A T = O(2<sup>n/2</sup>), S = O(2<sup>n/4</sup>) Algorithm for Certain NP-Complete Problems</a> - Schroeppel and Shamir (1981), the same time in less space.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Subset_sum_problem">Subset sum problem</a> - Wikipedia.</li>',
]
page('meet-in-the-middle/index.html', 'Meet in the Middle', body, 'cores/meet-in-the-middle.js', demo_js, demo_html, 'mmRunSS(); mmGrowth();', further)
