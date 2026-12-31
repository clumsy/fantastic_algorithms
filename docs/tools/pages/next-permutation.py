import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Take the number 13542. Which is the next larger number with the same digits?</p>
<p>You could write down all numbers that can be made of these five digits, sort them and look. There are 120. With ten digits there are more than three and a half million. But you don't need the list. The number itself is enough.</p>
<p>That is useful if you want to try everything. In which order do you visit five towns? Who sits next to whom? Begin with the smallest number, always take the next one, and you have seen every order exactly once. You never have to remember which ones you have had already.</p>
<p>I like it because you change as little as possible, and yet you never miss anything.</p>

<h3 id="three-digits">With Three Digits</h3>
<p>First a small one. These are all the numbers with the digits 1, 2 and 3:</p>
<table class="steps">
<tbody>
<tr><td>123</td><td>132</td><td>213</td><td>231</td><td>312</td><td>321</td></tr>
</tbody>
</table>
<p>From 123 to 132 only the last two have changed places. The 1 in front stays for as long as possible. Only when there is nothing larger with a 1 in front does the 2 come. It is like the mileage counter in a car. The digits at the back turn quickly, and the ones in front only when those behind them can't go any further.</p>
<p>So when can't it go any further at the back? When the digits <b>get smaller and smaller</b>, as in 32. Then this is already the largest order that they have.</p>

<h3 id="three-steps">Now 13542</h3>
<p>There are three small steps:</p>
<table class="steps words">
<thead><tr><th>step</th><th>what you do</th><th>result</th></tr></thead>
<tbody>
<tr><td>1</td><td>go from the back as long as it gets larger. 2, 4, 5, then comes 3, and that is smaller. So 542 is used up, and the 3 has to change</td><td>1 3 5 4 2</td></tr>
<tr><td>2</td><td>put the next larger digit from the tail in place of the 3. That is the 4. The 3 takes its place</td><td>1 4 5 3 2</td></tr>
<tr><td>3</td><td>now the tail should be as small as possible. Turn it round, 532 becomes 235</td><td class="result">1 4 2 3 5</td></tr>
</tbody>
</table>
<p>The next number is 14235:</p>
<img src="img/steps.svg" alt="three rows of five squares; in the first the 3 is orange and the falling tail 5 4 2 is blue; in the second 4 and 3 have changed places; in the third the tail has been turned round to 2 3 5"/>

<h3 id="why-it-works">Why Is It Exactly the Next One?</h3>
<p>You want to change something as far back as possible. In the tail 542 there is nothing left to gain, because it is falling already. So the 3 in front of it has to go up, and there is no way to change anything further back.</p>
<p>It should go up by as little as possible. Among 5, 4 and 2 the smallest digit that is larger than 3 is the 4. After that everything behind it may be as small as possible, so sorted.</p>
<p>And why is it enough to turn the tail round? Because it is still falling, even after the swap. The 3 has taken just the place of the 4, and it fits in there. A falling row read backwards is sorted.</p>
<p>Most of the time there is hardly anything to do. On average the falling tail is not even two digits long.</p>

<h3 id="the-same-digit-twice">The Same Digit Twice</h3>
<p>What if a digit comes twice, as in 1123? It makes no difference which of the two ones is in front. You don't want to see that number twice, and you won't. In step 1 look for a digit that is really smaller, not equal. In step 2 look for one that is really larger. Then every number comes just once.</p>
<p>In MISSISSIPPI there are many equal letters. It can be ordered in $34{,}650$ different ways, and not in the nearly forty million that eleven different letters would give.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you need the orders for:</p>
<ul>
<li><b>All orders, one after the other, sorted.</b> Take this.</li>
<li><b>The millionth order.</b> Then don't take a million steps. <a href="../permutation-rank/index.html">It can be calculated</a>.</li>
<li><b>A random order.</b> For that you <a href="../sattolo/index.html">shuffle</a>.</li>
<li><b>From one order to the next only two neighbours should change places.</b> That is possible as well, but then the orders aren't sorted. Bell ringers have been doing it for four hundred years.</li>
<li><b>The best order among very many.</b> With more than about twelve things there are too many to try. See for example <a href="../held-karp/index.html">the shortest round trip</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Begin with the smallest order.</b> If you begin in the middle, everything before it is missing.</p>
<p><b>Notice the end.</b> In 54321 nothing gets smaller when you go from the back. That is the last order. Most programs then turn everything round, begin again and tell you so.</p>
<p><b>Take the right partner.</b> In step 2 go from the back and take the first digit that is larger. Not the largest, and not simply the last.</p>
<p><b>The numbers grow very quickly.</b> Ten things have 3.6 million orders, and fifteen have more than a million million.</p>
<p>The method is already in a book by the Indian mathematician Narayana Pandita from the year 1356. Today C++ has it built in.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>next_order(a) {
  i <- the last place with a[i] &lt; a[i + 1]
  if there is none {         # it was the last order
    turn a round
    return "from the beginning"
  }
  j <- the last place with a[j] > a[i]
  swap a[i] and a[j]
  turn round everything behind place i
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Go on from 13542 step by step. Then type in letters of your own, such as aabc, begin with the first order and have all of them listed. How many are there if two letters are the same?</p>
'''
demo_js = ESC + r'''

let npA = null;
function npStart() { npA = document.getElementById('npin').value.split(document.getElementById('npin').value.includes(' ') ? /\s+/ : '').filter(s => s !== ''); npA.sort(); npShow('The first order is'); }
function npTyped() { npStart(); npA = document.getElementById('npin').value.split(document.getElementById('npin').value.includes(' ') ? /\s+/ : '').filter(s => s !== ''); npShow('We begin with'); }
function npStep() { if (!npA) npStart(); const more = nextPermutation(npA); npShow(more ? 'Next comes' : 'That was the last one. From the beginning it goes on with'); }
function npShow(msg) { document.getElementById('npout').innerHTML = '<p>' + msg + ' <b style="font-family: monospace;">' + escapeHtml(npA.join(' ')) + '</b>.</p>'; }
function npAll() {
    const items = document.getElementById('npin').value.split(document.getElementById('npin').value.includes(' ') ? /\s+/ : '').filter(s => s !== '');
    let count = 0; const first = [];
    for (const p of permutations(items)) { if (count < 60) first.push(p.join(items.some(s => s.length > 1) ? ' ' : '')); count++; if (count > 5e6) break; }
    let fact = 1; for (let i = 2; i <= items.length; i++) fact *= i;
    document.getElementById('npout').innerHTML = '<p>' + 'There are ' + count.toLocaleString() + (count > 5e6 ? ' and more' : '') + ' orders' + (count < fact && count <= 5e6 ? '. If all were different, there would be ' + fact.toLocaleString() : '') + (count > 60 ? '. These are the first 60:' : ':') + '</p><p style="font-family: monospace; word-break: break-all;">' + first.map(escapeHtml).join(' ') + (count > 60 ? ' …' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>digits or letters <input type="text" id="npin" value="13542" size="16" onchange="npTyped()" /></label>
  <button onClick="npStart()">First order</button>
  <button onClick="npStep()">Next order</button>
  <button onClick="npAll()">List all</button>
  <div id="npout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/356689.356692">Permutation Generation Methods</a> - Sedgewick (1977), a survey of this and other orders.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Permutation#Generation_in_lexicographic_order">Generation in lexicographic order</a> - Wikipedia, on the algorithm and Narayana Pandita.</li>',
 '<li><a href="../permutation-rank/index.html">Ranking Permutations</a> - jumping straight to the k-th permutation in the same order.</li>',
]
page('next-permutation/index.html', 'Next Permutation', body, 'cores/next-permutation.js', demo_js, demo_html, 'npTyped();', further)
