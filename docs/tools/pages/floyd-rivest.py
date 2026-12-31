import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A million people have told you what they earn. What does the one exactly in the middle earn? Half of them have less and half have more. That is the median, and newspapers like to write about it.</p>
<p>You could sort everybody by income and look in the middle. But that is a lot of work for a single number. You don't care about the order of the other $999{,}999$.</p>
<p>So do what the people who predict elections do. Ask a few thousand, picked at random. Then you know roughly where the middle is. Roughly isn't enough for us, but it helps. After that you only need to look closely in a small area, and there you find the exact answer.</p>
<p>It works for every place, not only for the middle. For the hundredth from the top, for example, or for the time within which $99$ percent of all requests were answered.</p>
<p>I like it because a survey that is only nearly right turns into an answer that is quite right.</p>

<h3 id="two-bracketing-elements">Twenty-One Numbers</h3>
<p>Here are $21$ numbers. We look for the one in the middle, so the eleventh from below. Five of them were picked at random, and they are blue:</p>
<table class="steps">
<tbody>
<tr><td class="result">42</td><td>39</td><td>4</td><td class="result">65</td><td>38</td><td>41</td><td>98</td></tr>
<tr><td>68</td><td>84</td><td>59</td><td>72</td><td class="result">66</td><td>12</td><td>55</td></tr>
<tr><td>77</td><td>30</td><td>82</td><td>94</td><td class="result">87</td><td>3</td><td class="result">18</td></tr>
</tbody>
</table>
<p>In order these five are $18, 42, 65, 66$ and $87$. The $65$ is in the middle of them. So the middle of all is probably near it. But a survey can be wrong, so stay on the safe side. Take one below and one above, $42$ and $66$. <b>Between those two the answer will be, almost certainly.</b></p>
<p>Now go through all $21$ numbers once and make three piles:</p>
<table class="steps words">
<thead><tr><th>below 42</th><th>from 42 to 66</th><th>above 66</th></tr></thead>
<tbody>
<tr><td>8 numbers</td><td class="result">42, 65, 59, 66, 55</td><td>8 numbers</td></tr>
</tbody>
</table>
<p>You only count the first and the last pile. Eight are below, so the eleventh of all is the third in the middle pile. Sort those five, $42, 55, 59$ and so on. The answer is $59$:</p>
<img src="img/bracket.svg" alt="the 21 numbers on a line from 0 to 100; five are blue, and between 42 and 66 the line is light blue; there are eight numbers on each side of this area, and 59 in it is orange"/>
<p>You have looked at each number once or twice and sorted only ten.</p>

<h3 id="a-million">With a Million</h3>
<p>Now it gets really good. Ask $10{,}000$ of a million. About $5{,}000$ of them lie below the middle, perhaps $50$ more or fewer. So take number $4{,}850$ and number $5{,}150$ of those you asked. That is three times the usual mistake to each side.</p>
<p>Each one that you asked stands for a hundred people. Between the two lie $300$ of them, so about $30{,}000$ of the million. The other $97$ percent are done with after a single pass.</p>
<p>And if the survey was wrong after all? Then the piles tell you. If there are too many in the first one, the answer is in there, and you go on searching in it. That costs time, but the result is never wrong.</p>

<h3 id="first-question">A Small Saving</h3>
<p>For each number you have two questions. Is it below $42$? Is it above $66$? Often the first one is enough. If you look for one of the smallest numbers, ask first whether it is above. Nearly all of them are, and then you can save the second question.</p>
<p>With a good survey the median takes about one and a half comparisons per number. And there is a proof that nobody can do it with fewer.</p>

<h3 id="the-classic-implementation">How Much Does It Save?</h3>
<p>I looked for the median of a million random numbers in three ways:</p>
<table class="steps words">
<thead><tr><th></th><th>comparisons per number</th><th>time</th></tr></thead>
<tbody>
<tr><td>sort them all</td><td>about 20</td><td>71 ms</td></tr>
<tr><td>quickselect, with one number as a guess</td><td>2.67</td><td>15 ms</td></tr>
<tr><td>with a survey</td><td class="result">1.65</td><td class="result">15 ms</td></tr>
</tbody>
</table>
<p>With plain numbers it is no quicker than quickselect. A computer compares two of them in no time. It is different if a comparison is expensive, with long names for example, or if you have to ask a person.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how much of the order you need:</p>
<ul>
<li><b>One place, exactly, and all numbers are in memory.</b> Take this, or quickselect if comparing is cheap.</li>
<li><b>The ten largest.</b> Then keep them in a <a href="../binary-heap/index.html">heap</a> and go through once.</li>
<li><b>About is enough, and the numbers keep coming.</b> See <a href="../t-digest/index.html">a summary in a few hundred points</a>.</li>
<li><b>You need many places, one after the other.</b> Then sort once, and you're done.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Really pick them at random.</b> The first five aren't a survey. If the numbers are sorted already, you get only the smallest ones. Shuffle first if you aren't sure.</p>
<p><b>Too few asked, too wide an area. Too many asked, too much work.</b> For a million, ten thousand are right. In general take $n$ to the power of two thirds.</p>
<p><b>Many equal numbers.</b> If half of all people earn the same, the middle pile can stay large for ever. So put equal ones on both sides.</p>
<p><b>An even number of people.</b> Then there isn't one in the middle but two. Decide which of them you want, or take the average.</p>
<p>Robert Floyd and Ronald Rivest published it in 1975. Rivest is the R in <a href="../rsa/index.html">RSA</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find(numbers, k) {              # the k-th from below
  if there are few: sort them and return the k-th
  asked <- some of them, picked at random, sorted
  u <- the one among asked a bit below place k
  v <- the one among asked a bit above it
  go through all numbers and make three piles
    low: less than u
    middle: from u to v
    high: more than v
  if k is in low
    return find(low, k)
  if k is in middle
    return find(middle, k - size of low)
  return find(high, k - size of low and middle)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose how many numbers there are and which place you are looking for. The page compares three ways. Take the smallest number of all. How many comparisons does each number need now, and why?</p>
'''
demo_js = ESC + r'''

function frGrowth() {
    growthChart(document.getElementById('frgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Float64Array.from({ length: n }, Math.random),
        copy: a => a.slice(),
        methods: [{ name: 'with a survey', run: a => floydRivest(a, a.length >> 1), order: n => n },
                  { name: 'sort them all', run: a => a.sort()[a.length >> 1], order: n => n * Math.log2(n) }],
        same: (a, b) => a === b });
}

function frRun() {
    const n = Math.max(10, Math.min(5000000, parseInt(document.getElementById('frn').value, 10) || 1000000));
    const frac = parseFloat(document.getElementById('frk').value), k = Math.min(n - 1, Math.floor(frac * n));
    const a = new Float64Array(n); for (let i = 0; i < n; i++) a[i] = Math.random();
    const s1 = { comparisons: 0 }, s2 = { comparisons: 0 };
    let b = a.slice(), t = performance.now(); const v1 = floydRivest(b, k, 0, n - 1, s1); const t1 = performance.now() - t;
    b = a.slice(); t = performance.now(); const v2 = quickselect(b, k, s2); const t2 = performance.now() - t;
    b = a.slice(); t = performance.now(); b.sort(); const t3 = performance.now() - t;
    const row = (name, c, ms, v) => '<tr><td>' + name + '</td><td>' + (c === null ? '—' : (c / n).toFixed(2)) + '</td><td>' + ms.toFixed(1) + '</td><td>' + v.toFixed(6) + '</td></tr>';
    document.getElementById('frout').innerHTML = '<p>Place ' + (k + 1).toLocaleString('en-US') + ' of ' + n.toLocaleString('en-US') + ' numbers. With a perfect survey it would take ' + ((n + Math.min(k, n - k)) / n).toFixed(2) + ' comparisons per number.</p>' +
        '<table class="trace"><tr><th></th><th>comparisons per number</th><th>thousandths of a second</th><th>found</th></tr>' +
        row('with a survey', s1.comparisons, t1, v1) + row('one guess', s2.comparisons, t2, v2) + row('sort them all', null, t3, b[k]) + '</table>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>numbers <input type="number" id="frn" value="1000000" min="10" max="5000000" style="width: 8em;" /></label>
  <label>place <select id="frk"><option value="0.5" selected>the middle</option><option value="0.25">a quarter from below</option><option value="0.01">1 percent from below</option><option value="0">the smallest</option></select></label>
  <button onClick="frRun()">Find it</button>
  <div id="frout"></div>
  <p>Finding the middle of more and more random numbers in your browser:</p>
  <div id="frgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360680.360691">Expected Time Bounds for Selection</a> - Floyd and Rivest (1975), the analysis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/360680.360694">Algorithm 489: The Algorithm SELECT</a> - Floyd and Rivest (1975), the implementation used here.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Floyd%E2%80%93Rivest_algorithm">Floyd-Rivest algorithm</a> - Wikipedia.</li>',
]
page('floyd-rivest/index.html', 'Floyd-Rivest Selection', body, 'cores/floyd-rivest.js', demo_js, demo_html, 'frRun(); frGrowth();', further)
