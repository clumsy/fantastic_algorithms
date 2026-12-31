import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are at the reception of a small hotel. The guests come one after the other, and each of them likes only some of the rooms. Everybody wants a key at once. Later you can't move anybody any more, and you don't know who is still to come.</p>
<p>So you give the first guest a room. And then the next one comes and wants exactly this one, no other. If only you had known!</p>
<p>Is there a way to be right as often as possible, even if you know nothing about the future? There is, and it is surprisingly simple. <b>You shuffle the rooms once in the morning</b>, and then you stick to that order.</p>
<p>The same question comes up millions of times a day. Which advertisement does a visitor get to see? Which taxi goes to which customer? The answer has to come at once, and nobody knows who will be next.</p>
<p>I like it because one bit of chance at the beginning beats every clever rule on the way.</p>

<h3 id="two-rooms">Two Rooms</h3>
<p>There is a red room and a blue one. The first guest likes both. The second likes only one of them, but you don't know which yet. How many guests get a room?</p>
<table class="steps words">
<thead><tr><th>first guest gets</th><th>second wants red</th><th>second wants blue</th></tr></thead>
<tbody>
<tr><td>always red</td><td>1</td><td>2</td></tr>
<tr><td>always blue</td><td>2</td><td>1</td></tr>
<tr><td>toss a coin</td><td class="result">1.5 on average</td><td class="result">1.5 on average</td></tr>
</tbody>
</table>
<p>Whatever fixed rule you have, somebody can send you just the wrong guest. Then only one of two is happy. With the coin nobody can do that, because nobody knows what you will do.</p>

<h3 id="greedy-gets-half">Take Any Free Room</h3>
<p>Let us take four rooms and four guests. The first likes all of them, the second only 2, 3 and 4, the third only 3 and 4, and the last only 4. If you knew that beforehand, you would give 1, 2, 3 and 4, and all of them would be happy.</p>
<p>Suppose you always give away the last free room. Then the first guest gets 4, the second gets 3, and for the other two nothing is left. That is half.</p>
<p>It can never be worse than half, whatever free room you give away. Think of somebody who could have had a room but goes away with nothing. Then this room must have been given to somebody else. So for each guest who is sent away there is one who has got a key.</p>

<h3 id="ranking">Shuffle Once</h3>
<p>Now write the room numbers on cards and shuffle them in the morning. With me the order is 2, 4, 1, 3. Each guest gets the free room they like that comes <b>first in this order</b>:</p>
<table class="steps words">
<thead><tr><th>guest</th><th>likes</th><th>still free of these</th><th>gets</th></tr></thead>
<tbody>
<tr><td>first</td><td>1, 2, 3, 4</td><td>2, 4, 1, 3</td><td class="result">2</td></tr>
<tr><td>second</td><td>2, 3, 4</td><td>4, 3</td><td class="result">4</td></tr>
<tr><td>third</td><td>3, 4</td><td>3</td><td class="result">3</td></tr>
<tr><td>fourth</td><td>4</td><td></td><td>nothing</td></tr>
</tbody>
</table>
<img src="img/triangle.svg" alt="four guests and four rooms twice, with grey lines for what each guest likes; on the left always the last free room is given away and two guests get one; on the right the rooms are given away in the order 2, 4, 1, 3 and three guests get one"/>
<p>Three out of four. There are 24 ways to shuffle four cards, and over all of them it is $2.8$ guests on average. With many guests it goes down to</p>
<p>$$1 - \frac1e \approx 0.632$$</p>
<p>of what would have been possible. So that is 63 out of 100 and not 50. And the best thing is that <b>nobody can promise more</b> if they have to decide at once. That has been proved.</p>

<h3 id="why-only-once">Why Only Once?</h3>
<p>You could toss a coin for each guest anew. But then you can be led astray again, and in the worst case hardly more than half is left.</p>
<p>With a fixed order the rooms at the back stay free for as long as possible. Whoever can live in many rooms gets one from the front. The ones at the back are kept for those who come later and are choosy. So without knowing anything about the future, you keep something for it.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know beforehand:</p>
<ul>
<li><b>One after the other, at once and for good.</b> Take this.</li>
<li><b>You know all the guests beforehand.</b> Then find the best plan. See <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>.</li>
<li><b>Guests may be moved.</b> Then help each newcomer by a chain of moves. In the end you have the best plan as well.</li>
<li><b>The guests come in random order.</b> Then even a simple rule gets 63 percent, and with this one it is even more.</li>
<li><b>Some guests pay more than others.</b> For that there are related methods. They too keep something back for later.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't shuffle anew in between.</b> The order from the morning holds all day.</p>
<p><b>Always give a room away if one is free.</b> If you send somebody away to be careful, you may lose this guest and gain nobody.</p>
<p><b>Don't show anybody the order.</b> Whoever knows it can again send you the wrong guests.</p>
<p><b>63 percent is the worst case.</b> On an ordinary day it is much more. In the demo you see how large the difference is.</p>
<p>Richard Karp, Umesh Vazirani and Vijay Vazirani found this in 1990. In books it is called Ranking.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>in the morning:
  order <- the rooms, well shuffled

when a guest comes {
  for each room in order
    if it is free and the guest likes it {
      give the guest this room, for good
      stop
    }
  send the guest away
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A hundred guests come to a hundred rooms, each one choosier than the last, as with the four above. Three hundred times the rooms are shuffled anew. The bars show how often so many got a room. The orange line is the rule "always the last free room". Then take guests with a random taste. How large is the difference there?</p>
'''
demo_js = ESC + r'''

function rkRun() {
    const kind = document.getElementById('rkk').value, n = +document.getElementById('rkn').value, trials = 300;
    const arr = kind === 'triangle' ? triangleInstance(n) : Array.from({ length: n }, () => [...Array(n).keys()].filter(() => Math.random() < 3 / n));
    const M = maxBipartite(n, arr), bad = greedyOnline(n, arr, f => f[f.length - 1]);
    const sizes = []; for (let k = 0; k < trials; k++) sizes.push(ranking(n, arr).size);
    const avg = sizes.reduce((a, b) => a + b, 0) / trials, lo = Math.min(...sizes), hi = Math.max(...sizes);
    // a histogram of Ranking's sizes as a fraction of the maximum
    const bins = 20, cnt = new Array(bins).fill(0); sizes.forEach(s => cnt[Math.min(bins - 1, Math.floor(s / Math.max(1, M) * bins))]++);
    const top = Math.max(...cnt), X = f => 30 + f * 420;
    let svg = '<svg viewBox="0 0 480 160" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="how many guests got a room, for each way to shuffle">';
    cnt.forEach((c, b) => svg += '<rect x="' + X(b / bins) + '" y="' + (130 - 110 * c / top) + '" width="' + (420 / bins - 2) + '" height="' + (110 * c / top) + '" fill="#dde6ff" stroke="blue"/>');
    [[bad / Math.max(1, M), 'darkorange', 'last free room', 20], [1 - 1 / Math.E, 'gray', '63 %', 36]].forEach(([f, c, l, y]) => svg += '<line x1="' + X(f) + '" y1="10" x2="' + X(f) + '" y2="130" stroke="' + c + '" stroke-dasharray="4,3"/><text x="' + (X(f) - 3) + '" y="' + y + '" text-anchor="end" font-size="13" fill="' + c + '">' + l + '</text>');
    [0, 0.5, 1].forEach(f =>
         svg += '<text x="' + X(f) + '" y="146" text-anchor="middle" font-size="13" fill="gray">' + ['nobody', 'half', 'all'][2 * f] + '</text>');
    document.getElementById('rkfig').innerHTML = svg + '</svg>';
    document.getElementById('rknote').textContent = 'At best ' + M + ' guests could get a room. If you always give away the last free one, it is ' + bad + '. With shuffled rooms it is ' + avg.toFixed(1) + ' on average, that is ' + (100 * avg / Math.max(1, M)).toFixed(1) + '%. In ' + trials + ' tries it was between ' + lo + ' and ' + hi + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>guests <select id="rkk" onchange="rkRun()"><option value="triangle" selected>choosier and choosier</option><option value="random">each likes about three rooms</option></select></label>
  <label>how many <select id="rkn" onchange="rkRun()"><option>20</option><option selected>100</option><option>400</option></select></label>
  <button onClick="rkRun()">Again</button>
  <div id="rkfig"></div>
  <p id="rknote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/100216.100262">An Optimal Algorithm for On-line Bipartite Matching</a> - Karp, Vazirani and Vazirani (1990).</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - the offline maximum matching it is compared with.</li>',
]
page('online-matching/index.html', 'Online Bipartite Matching by Ranking', body, 'cores/online-matching.js', demo_js, demo_html, 'rkRun();', further)
