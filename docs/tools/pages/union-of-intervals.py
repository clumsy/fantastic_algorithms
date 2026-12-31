import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a list from a museum. For every visitor it says when they came and when they left. How many were inside at the busiest moment? For how many hours was anybody there at all?</p>
<p>You could take each minute of the day and count who was there. Or you compare every visitor with every other. Both take long, and both are unnecessary.</p>
<p>Stand at the door in your mind. When somebody comes in, add one. When somebody leaves, take one off. The highest number is the busiest moment. And whenever the counter shows zero, the museum is empty.</p>
<p>The same few lines tell you how many meeting rooms an office needs, when you are free this week, and for how long a server was down last month.</p>
<p>I like it because you sort once and count, and a whole handful of questions is answered.</p>

<h3 id="one-sweep">Three Visitors</h3>
<p>Ann is there from $10$ to $13$, Bob from $11$ to $15$, and Cleo from $17$ to $18$. Forget who belongs to which time, and only write down what happens at the door, in order:</p>
<table class="steps">
<thead><tr><th>time</th><th>at the door</th><th>inside</th></tr></thead>
<tbody>
<tr><td>10</td><td>+1</td><td>1</td></tr>
<tr><td>11</td><td>+1</td><td class="result">2</td></tr>
<tr><td>13</td><td>−1</td><td>1</td></tr>
<tr><td>15</td><td>−1</td><td class="result">0</td></tr>
<tr><td>17</td><td>+1</td><td>1</td></tr>
<tr><td>18</td><td>−1</td><td class="result">0</td></tr>
</tbody>
</table>
<p>Everything is in the last column. The largest number is $2$, from $11$ to $13$. The counter leaves zero at $10$ and comes back at $15$. It leaves zero again at $17$ and comes back at $18$. So somebody was there from $10$ to $15$ and from $17$ to $18$, six hours in all.</p>
<p>If you only add up the visits, you get $3 + 4 + 1 = 8$ hours. That is too much, because from $11$ to $13$ there were two, and those hours were counted twice.</p>
<p>With more visitors nothing changes. The lines at the top are the visits, and the steps below show how many are inside:</p>
<img src="img/sweep.svg" alt="seven visits as lines, and below them a staircase that goes up at each beginning and down at each end; three stretches where it is above zero are marked in blue, 15 hours together, and the highest step is 3"/>

<h3 id="the-fewest-stabbing-points">The Guard's Rounds</h3>
<p>A guard should see every visitor at least once. She wants to walk through the museum as few times as possible. When should she go?</p>
<p>Think of the visitor who leaves first. That is Ann, at $13$. The guard has to go before that. But why earlier than necessary? <b>The best moment is just before Ann leaves.</b> Nobody else has left by then, and the later she goes, the more of the others have come.</p>
<p>At $13$ she sees Ann and Bob. Cross out both. Of those who are left, Cleo leaves first, at $18$. So the second round is then, and two rounds are enough.</p>
<p>Fewer is impossible. Ann and Cleo were never there at the same time, so one round can't be enough for both. It is always like that. For each round there is one visitor who had left before the next one came, and each of those needs a round of their own.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know and what you ask:</p>
<ul>
<li><b>One question about all visits.</b> Sort and count, as above. A million visits take about a second.</li>
<li><b>They come in one after the other, right now.</b> Then you don't even have to sort. A counter at the door is enough.</li>
<li><b>Who was there at a certain time, asked again and again.</b> Build an <a href="../interval-tree/index.html">interval tree</a>.</li>
<li><b>Areas and not stretches of time.</b> A sweep works there too. See <a href="../rectangle-union/index.html">the area under many rectangles</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>One leaves at $13$ and another comes at $13$.</b> Did they meet? You have to decide, and it changes the answer. For meeting rooms they didn't, because the second can use the same room. Then sort the one who leaves first. The code here says that they met, and lets the newcomer in first.</p>
<p><b>Comparing neighbours only isn't enough.</b> If you want to join visits that overlap, don't look only at the one before. A long visit can still go on when the next two are already over. Remember the latest end so far, or use the counter.</p>
<p><b>Over midnight.</b> Somebody who comes at $23$ and leaves at $1$ has an end before the beginning. Write times with the date, or cut the visit in two at midnight.</p>
<p>In books the visits are intervals, and all the hours together are their union. Victor Klee asked in 1977 whether there is a faster way than sorting. There isn't, if you may only compare times.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>at_the_door(visits) {
  E <- (start, +1) and (end, -1) for each visit
  sort E by time; if two are equal, +1 first
  inside <- 0
  for (time, d) in E {
    if inside = 0: somebody is there from now on
    inside <- inside + d
    most <- max(most, inside)
    if inside = 0: the museum is empty from now on
  }
}

rounds(visits) {
  sort by end; last <- long ago
  for each visit (start, end):
    if start > last: last <- end; go at last
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each line is one visitor. Below them in blue is the time when somebody was there, the red line is the busiest moment, and the dashed lines are the guard's rounds. Try twice as many visitors. The busiest moment changes a lot, the number of rounds hardly at all.</p>
'''
demo_js = ESC + r'''

let ivI = [];
function ivNew(n) { ivI = Array.from({ length: n }, () => { const l = 8 * 60 + Math.floor(Math.random() * 16) * 30, d = 30 * (1 + Math.floor(Math.random() * 4)); return [l, Math.min(l + d, 18 * 60)]; }).sort((a, b) => a[0] - b[0]); ivDraw(); }
function ivDraw() {
    const W = 520, row = 12, H = 60 + ivI.length * row, X = m => 20 + (m - 480) / 600 * (W - 40), hm = m => String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
    const M = mergeIntervals(ivI), mo = maxOverlap(ivI), S = stabbingPoints(ivI);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="visits as lines">';
    for (let h = 8; h <= 18; h += 2) svg += '<line x1="' + X(h * 60) + '" y1="10" x2="' + X(h * 60) + '" y2="' + (H - 20) + '" stroke="#999999" stroke-opacity="0.3"/><text x="' + X(h * 60) + '" y="' + (H - 6) + '" text-anchor="middle" font-size="11" fill="gray">' + h + ':00</text>';
    ivI.forEach(([l, r], k) => svg += '<line x1="' + X(l) + '" y1="' + (20 + k * row) + '" x2="' + X(r) + '" y2="' + (20 + k * row) + '" stroke="currentColor" stroke-width="5"/>');
    M.forEach(([l, r]) => svg += '<line x1="' + X(l) + '" y1="' + (H - 30) + '" x2="' + X(r) + '" y2="' + (H - 30) + '" stroke="#2962ff" stroke-width="6"/>');
    S.forEach(p => svg += '<line x1="' + X(p) + '" y1="12" x2="' + X(p) + '" y2="' + (H - 36) + '" stroke="darkgreen" stroke-dasharray="3,3"/>');
    if (mo.at !== null) svg += '<line x1="' + X(mo.at) + '" y1="12" x2="' + X(mo.at) + '" y2="' + (H - 36) + '" stroke="#d63031" stroke-width="2"/>';
    document.getElementById('ivfig').innerHTML = svg + '</svg>';
    const len = unionLength(ivI);
    document.getElementById('ivnote').textContent = ivI.length + (ivI.length === 1 ? ' visitor. ' : ' visitors. ') + 'Somebody was there for ' + Math.floor(len / 60) + ' h ' + (len % 60) + ' min, in ' + M.length + (M.length === 1 ? ' stretch' : ' stretches') + ' (blue). At most ' + mo.depth + (mo.depth === 1 ? ' was' : ' were') + ' inside at once, at ' + hm(mo.at) + ' (red). ' + S.length + (S.length === 1 ? ' round of the guard is' : ' rounds of the guard are') + ' enough to see everybody (dashed).';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="ivNew(8)">8 visitors</button> <button onClick="ivNew(20)">20 visitors</button> <button onClick="ivNew(40)">40 visitors</button>
  <div id="ivfig"></div>
  <p id="ivnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/length-of-segments-union.html">Length of the Union of Segments</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2318871">Can the Measure of ∪[aᵢ, bᵢ] Be Computed in Less Than O(n log n) Steps?</a> - Klee (1977), American Mathematical Monthly.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0201013">Algorithms for Minimum Coloring, Maximum Clique, Minimum Covering by Cliques, and Maximum Independent Set of a Chordal Graph</a> - Gavril (1972), SIAM Journal on Computing: the interval-graph results behind these greedy answers.</li>',
]
page('union-of-intervals/index.html', 'Unions of Intervals', body, 'cores/union-of-intervals.js', demo_js, demo_html, 'ivNew(20);', further)
