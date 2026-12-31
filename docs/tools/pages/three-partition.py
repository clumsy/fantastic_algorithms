import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends come home from the shops with five bags. They weigh 4, 3, 2, 2 and 1 kilos. Nobody wants to carry more than the others, and nothing may be repacked. Can that be done?</p>
<p>Together that is 12 kilos, so 4 for each. You try a little, and you find it. But with thirty bags you can try for ever. There are 200 million million ways to share them out.</p>
<p>And what if you don't find anything? Then you still don't know whether there is nothing or whether you haven't tried long enough. The method here <b>always knows for certain</b>.</p>
<p>The same thing turns up when three machines should finish their jobs at the same time, and when an inheritance is divided.</p>
<p>I like it because you never have to ask about the third one. If the first two are right, the third is right too.</p>

<h3 id="two-sums-are-enough">Five Bags</h3>
<p>Take one bag after the other. After each one, write down <b>what the first and the second may be carrying by now</b>. The third has the rest, so you don't need to write him down.</p>
<p>The bag with 4 kilos goes to the first, or to the second, or to the third. So the two have 4 and 0, or 0 and 4, or 0 and 0. The first two are mirror images, so I write down only one of them:</p>
<table class="steps words">
<thead><tr><th>bag</th><th>new, first and second</th></tr></thead>
<tbody>
<tr><td>4</td><td>4 and 0</td></tr>
<tr><td>3</td><td>3 and 0, 4 and 3</td></tr>
<tr><td>2</td><td>2 and 0, 3 and 2, 4 and 2</td></tr>
<tr><td>2</td><td>2 and 2, <b>4 and 4</b></td></tr>
<tr><td>1</td><td>1 and 0, 2 and 1, 3 and 1, 4 and 1, 3 and 3</td></tr>
</tbody>
</table>
<p>If somebody would have more than 4, you cross it out at once, for it can never come right again. After the fourth bag there is 4 and 4. So the first two are done, and the last bag goes to the third.</p>
<p>And who gets what? For that you remember how you came to each entry. Before 4 and 4 there was 4 and 2, so the second got the bag with 2. Before that there was 4 and 0. So go back step by step: the first has the 4, the second has 2 and 2, and for the third there are 3 and 1. In this table each box says after how many bags you can get there. Only 1 and 1 never comes:</p>
<img src="img/table.svg" alt="a table with five rows and five columns, how much the first and the second carry; in each box stands after how many bags it can be reached, and an orange way goes from 0 and 0 to 4 and 0, to 4 and 2 and to 4 and 4"/>

<h3 id="how-much">Why Is That So Few?</h3>
<p>There are 243 ways to give five bags to three people. But the table has only 25 boxes. Many ways lead to the same box, and <b>how you got there doesn't matter</b> for what comes after. So you need to go on from each box only once.</p>
<p>With thirty bags, 498 kilos together, each has to carry 166. So the table has 167 times 167 boxes, not quite 28,000. You go through it thirty times. My computer needs a few thousandths of a second for that.</p>
<p>The weight is what matters, then, and not the number of bags. If you weigh in grams instead of kilos, the table has a million times as many boxes. Then this doesn't work any more. For large numbers nobody knows a quick way at all.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at the numbers first:</p>
<ul>
<li><b>Small whole numbers, and it has to be exactly the same.</b> Take this.</li>
<li><b>Only two people.</b> Then a <a href="../dynamic-programming/index.html">single row</a> is enough instead of a table.</li>
<li><b>Large numbers, but only about thirty things.</b> Then divide the things into two halves and let them <a href="../meet-in-the-middle/index.html">meet in the middle</a>.</li>
<li><b>Roughly the same is good enough.</b> Begin with the heaviest bag, and always give the next one to whoever has least. That is quick and mostly quite fair.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Can it be divided by three at all?</b> If all the bags together weigh 13 kilos, you needn't begin.</p>
<p><b>Is one bag too heavy?</b> If one weighs more than a third, it doesn't work either.</p>
<p><b>Don't use a bag twice.</b> With each bag go on only from entries that were there before it. Otherwise it is counted for the first and once more for the second.</p>
<p><b>The same weight isn't the same number.</b> Somebody may get one heavy bag and another four light ones.</p>
<p><b>Remember the way.</b> If you want to know who gets what, you need a table for each bag. That is most of the memory.</p>
<p>In books this is called three-way partition. Something else is called 3-partition: there everybody has to get exactly three things.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>share_out(bags) {
  if the sum can't be divided by 3: return no
  goal <- sum / 3
  possible <- { (0, 0) }           # first and second
  for bag in bags {
    new <- a copy of possible     # the third takes it
    for (a, b) in possible {
      if a + bag &lt;= goal: new.add((a + bag, b))
      if b + bag &lt;= goal: new.add((a, b + bag))
    }
    possible <- new
  }
  return is (goal, goal) in possible?
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the five bags. Change them, or let thirty bags be made up. For how many of your own examples is there no way?</p>
'''
demo_js = ESC + r'''

function tpRun() {
    const xs = document.getElementById('tpx').value.split(/[\s,]+/).filter(Boolean).map(Number), out = document.getElementById('tpout');
    if (!xs.length || xs.some(x => !Number.isInteger(x) || x < 0)) { out.innerHTML = '<p>Type in whole numbers, none below zero.</p>'; return; }
    const total = xs.reduce((s, x) => s + x, 0);
    if (total / 3 > 3000) { out.innerHTML = '<p>Each would have to carry ' + Math.round(total / 3).toLocaleString() + '. The table for that would be too large for this page.</p>'; return; }
    const t = performance.now(), g = threePartition(xs), ms = performance.now() - t;
    if (!g) { out.innerHTML = '<p><b>It can’t be done.</b> ' + (total % 3 ? 'Together that is ' + total + ', and that can’t be divided by 3.' : 'Each would have to carry ' + total / 3 + ', but there is no way to share it out like that.') + ' It took ' + ms.toFixed(1) + ' thousandths of a second.</p>'; return; }
    const groups = [1, 2, 3].map(k => xs.filter((_, i) => g[i] === k));
    out.innerHTML = '<p><b>Each carries ' + total / 3 + '.</b> ' + groups.map((gr, k) => ['The first', 'the second', 'the third'][k] + ' has ' + gr.join(', ')).join('; ') + '. It took ' + ms.toFixed(1) + ' thousandths of a second.</p>';
}
function tpRandom() {
    const xs = Array.from({ length: 30 }, () => 1 + Math.floor(Math.random() * 30));
    while (xs.reduce((s, x) => s + x, 0) % 3) xs[0]++;
    document.getElementById('tpx').value = xs.join(' '); tpRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>bags <input type="text" id="tpx" value="4 3 2 2 1" size="40" oninput="tpRun()" /></label>
  <button onClick="tpRandom()">Thirty bags</button>
  <div id="tpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Multiway_number_partitioning">Multiway number partitioning</a> - Wikipedia, on splitting numbers into k groups of near-equal sum.</li>',
 '<li><a href="../meet-in-the-middle/index.html">Meet in the Middle</a> - subset sum when the numbers are large.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the two-way version, Partition Equal Subset Sum.</li>',
]
page('three-partition/index.html', 'Three-Way Partition', body, 'cores/three-partition.js', demo_js, demo_html, 'tpRun();', further)
