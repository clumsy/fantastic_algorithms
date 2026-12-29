import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Version $1$ of your program worked, and version $1{,}000$ crashes. Which version brought the
bug in? Test version $500$. If it works, the bug came later, and otherwise not. Either way half of the
versions are out. After ten tests you know.</p>
<p>That is binary search. You may know it as a way to find a word in a dictionary, but it can do more. It
works for every question whose answer is no for a while and then yes for ever.</p>
<p>The idea is old, and still people get it wrong. Donald Knuth writes that the first binary search was
printed in 1946, and the first one that is right for every length only in 1962. The one in the Java library
had a bug that nobody noticed for nine years.</p>
<p>I like it because one loop finds a word, the right size for a truck and the root of an equation. You only
have to ask another question.</p>

<h3 id="twelve-versions">Twelve Versions</h3>
<p>Take twelve versions, with the numbers $0$ to $11$. The later ones crash. Which is the first that does?</p>
<p>Test one in the middle, version $6$. It crashes. So the first one is $6$ or comes before it, and you can
forget all the others. Now $0$ to $5$ are open. Test version $3$. It works, so $0$ to $3$ are out. Go on like
this:</p>
<table class="steps">
<thead><tr><th>open</th><th>test</th><th>crashes?</th></tr></thead>
<tbody>
<tr><td>0 to 11</td><td>6</td><td>yes</td></tr>
<tr><td>0 to 5</td><td>3</td><td>no</td></tr>
<tr><td>4 and 5</td><td>5</td><td>yes</td></tr>
<tr><td>4</td><td>4</td><td>no</td></tr>
<tr><td>none</td><td></td><td class="result">it is 5</td></tr>
</tbody>
</table>
<p>Version $4$ works and version $5$ crashes. So $5$ is the first, and you needed four tests.</p>
<p><b>How many tests does it take?</b> Every test throws away at least half of what is open. From twelve at most
six are left, then three, then one, then none. A thousand versions take $10$ tests, and a million take $20$. In
general $n$ versions take at most $\lceil \log_2(n + 1) \rceil$.</p>

<h3 id="two-borders">Two Borders</h3>
<p>To write this as a program, keep two borders. Everything before $lo$ works. Everything from $hi$ on crashes.
What lies between them is open.</p>
<p><b>At the start</b> nothing is known, so $lo = 0$ and $hi = 12$. After the tests of $6$ and $3$ you have
$lo = 4$ and $hi = 6$, and only $4$ and $5$ are open.</p>
<p>Test a version $mid$ between the borders:</p>
<ul>
<li>It crashes. Then $hi$ moves to $mid$, because from there on everything crashes.</li>
<li>It works. Then $lo$ moves to $mid + 1$, because everything before that works.</li>
</ul>
<p>When the borders meet, nothing is open, and $lo$ is the first version that crashes. If none does, $lo$ ends at
$12$, one place after the last.</p>
<p><b>Don't forget the $+ 1$.</b> Say that only version $4$ is open. The middle is $4$, and it works. If $lo$ now
moved to $mid$, it would stay at $4$, and the next test would be the same again, for ever. You can try this in the
demo.</p>
<p><b>The bug in the Java library</b> was in the line for the middle, $(lo + hi) / 2$. With more than a billion
elements the sum gets too large for a $32$-bit number and turns negative. Write $lo + (hi - lo) / 2$ instead, and it
can't happen. Joshua Bloch reported it in 2006.</p>

<h3 id="in-a-sorted-list">In a Sorted List</h3>
<p>Now there are twelve numbers in order, at the places $0$ to $11$. Where is the first $7$? Ask at a place whether its
number is at least $7$. The answers are no, no, no, no, no, and then yes to the end. So it is the same question as
before, and even the four tests are the same:</p>
<img src="img/steps.svg" alt="the first 7 in the sorted list 1 2 4 4 6 7 7 7 9 11 12 15: tests at the places 6, 3, 5 and 4 leave 0 to 5, then 4 and 5, then 4 open, and then nothing; numbers known to be less than 7 are blue, those known to be at least 7 red, and the answer is place 5" style="display: block; width: 90%; margin: 2em auto;"/>
<p>If the list has no $7$, you get the place where it belongs. This is called the lower bound of $7$.</p>

<h3 id="lower-and-upper-bounds">Lower and Upper Bounds</h3>
<p>Ask another question: is the number larger than $7$? Now you find the first place after the last $7$, which is $8$. This
is the upper bound. The first $7$ is at $5$, so there are $8 - 5 = 3$ of them.</p>
<p>Many people write a binary search that stops as soon as it hits a $7$. That finds one of the three, but you don't know
which.</p>
<p>Other posts need exactly these two. <a href="../patience-sorting/index.html">Patience Sorting</a> looks for the right pile
of cards with a lower bound, and <a href="../suffix-array/index.html">Suffix Arrays and LCP</a> finds all the places of a
word in a text with both.</p>

<h3 id="searching-on-the-answer">Searching on the Answer</h3>
<p>Ten packages weigh $3, 2, 2, 4, 1, 4, 7, 2, 5$ and $1$. A truck has to bring them away in this order, with one trip
a day, and you have three days. How much must it be able to carry?</p>
<p><b>Try a size.</b> With $12$ it works: $12$ on the first day, $11$ on the second and $8$ on the third. With $11$ it takes four
days. To check one size you only load the truck in your head, day by day.</p>
<p><b>A larger truck never does worse.</b> So for small sizes the answer is no, and from some size on it is yes. There is no list
here, but you can search all the same. The size is at least $7$, the heaviest package, and at most $31$, all of them. Five
checks find the $12$.</p>
<p>This works whenever a guess is easy to check and more can't hurt: the shortest time, the largest distance, the smallest
load. For the root of an equation, halve an interval in which the sign changes. After $40$ steps between $1$ and $2$ you know
$\sqrt 2$ to twelve digits.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># p says no for a while, and then yes for ever
partition_point(lo, hi, p) {
  while lo < hi {
    mid <- lo + (hi - lo) / 2
    if p(mid): hi <- mid
    else: lo <- mid + 1
  }
  # the first yes, or hi if there is none
  return lo
}
lower_bound(a, x) = partition_point(0, n, i -> a[i] >= x)
upper_bound(a, x) = partition_point(0, n, i -> a[i] > x)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can step through the search for the first $7$, or for another number in
a list of your own. Blue places are known to be too small, red ones are not. Under
it you find the truck and the packages.</p>
<p>Then <em>break it</em>: leave out the $+ 1$. It looks harmless, since the
range still gets smaller at first. What happens when only one place is left?</p>
'''
demo_js = ESC + r'''

let bsSteps = [], bsK = 0, bsA = [], bsX = 0, bsRes = 0, bsBroken = false;
function bsRun() {
    const out = document.getElementById('bsout');
    bsA = document.getElementById('bsa').value.split(/[\s,]+/).filter(Boolean).map(Number); bsX = +document.getElementById('bsx').value;
    if (bsA.some(v => !isFinite(v)) || !isFinite(bsX)) { out.textContent = 'Numbers only.'; return; }
    if (bsA.some((v, i) => i && v < bsA[i - 1])) { out.textContent = 'The list must be sorted. Otherwise the answers go from no to yes and back.'; return; }
    bsBroken = document.getElementById('bsbreak').checked; bsSteps = []; bsK = 0;
    bsRes = bsBroken ? partitionPointBroken(0, bsA.length, i => bsA[i] >= bsX, bsSteps) : lowerBound(bsA, bsX, bsSteps);       // null: it never ends
    bsDraw();
}
function bsStep(d) { bsK = Math.max(0, Math.min(bsSteps.length, bsK + d)); bsDraw(); }
function bsDraw() {
    const n = bsA.length, C = Math.min(40, 460 / Math.max(1, n)), st = bsSteps[bsK], end = bsSteps[bsSteps.length - 1], hangs = bsRes === null, lo = st ? st.lo : hangs ? end.lo : bsRes, hi = st ? st.hi : hangs ? end.hi : bsRes;
    let svg = '<svg viewBox="0 0 ' + (n * C + 10) + ' 52" width="' + (n * C + 10) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    bsA.forEach((v, i) => {
        const fill = i < lo ? 'blue' : i >= hi ? 'red' : 'none', op = fill === 'none' ? 0 : 0.18;
        svg += '<rect x="' + (5 + i * C) + '" y="6" width="' + (C - 3) + '" height="28" fill="' + fill + '" fill-opacity="' + op + '" stroke="gray" stroke-opacity="0.6"/>';
        if (st && i === st.mid) svg += '<rect x="' + (4 + i * C) + '" y="5" width="' + (C - 1) + '" height="30" fill="none" stroke="' + (st.p ? 'red' : 'blue') + '" stroke-width="2.5"/>';
        svg += '<text x="' + (5 + i * C + (C - 3) / 2) + '" y="25" text-anchor="middle" font-size="12" fill="currentColor">' + v + '</text><text x="' + (5 + i * C + (C - 3) / 2) + '" y="48" text-anchor="middle" font-size="9" fill="gray">' + i + '</text>';
    });
    document.getElementById('bsfig').innerHTML = svg + '</svg>';
    const again = st && bsK && bsSteps[bsK - 1].lo === st.lo && bsSteps[bsK - 1].hi === st.hi;
    document.getElementById('bsout').textContent = hangs && !st ? 'It never ends. Only place ' + end.lo + ' is left, and ' + bsA[end.lo] + ' < ' + bsX + '. So lo ← ' + end.lo + ', where it is already, and the next step is the same again. The program hangs. With mid + 1 the answer would be ' + lowerBound(bsA, bsX) + '.' : st ? 'Test ' + (bsK + 1) + ' of ' + bsSteps.length + ': ' + (st.hi - st.lo === 1 ? 'only place ' + st.lo + ' is' : 'places ' + st.lo + ' to ' + (st.hi - 1) + ' are') + ' open. At place ' + st.mid + ' is ' + bsA[st.mid] + ', which is ' + (st.p ? 'at least ' : 'less than ') + bsX + ', so ' + (st.p ? 'hi ← ' + st.mid : 'lo ← ' + (bsBroken ? st.mid : st.mid + 1)) + '.' + (again ? ' The same as before.' : '')
        : 'Done after ' + bsSteps.length + ' test' + (bsSteps.length === 1 ? '' : 's') + ': the lower bound of ' + bsX + ' is ' + bsRes + (bsRes < n && bsA[bsRes] === bsX ? ', where it is; ' + countEqual(bsA, bsX) + ' cop' + (countEqual(bsA, bsX) === 1 ? 'y' : 'ies') + ' in all.' : ', where it would be inserted.');
}
function bsCap() {
    const w = document.getElementById('bsw').value.split(/[\s,]+/).filter(Boolean).map(Number), d = Math.floor(+document.getElementById('bsd').value), out = document.getElementById('bscap');
    if (!w.length || w.some(v => !(v > 0)) || !(d >= 1)) { out.textContent = 'Positive weights and at least one day.'; return; }
    let probes = 0; const lo = Math.max(...w), hi = w.reduce((a, b) => a + b, 0);
    const c = partitionPoint(lo, hi + 1, cap => { probes++; return daysNeeded(w, cap) <= d; });
    out.textContent = 'The truck must carry ' + c + '. That took ' + probes + ' checks between ' + lo + ' and ' + hi + '. With ' + c + ' it takes ' + daysNeeded(w, c) + (daysNeeded(w, c) === 1 ? ' day' : ' days') + (c > lo ? ', and with ' + (c - 1) + ' it would take ' + daysNeeded(w, c - 1) : ', and a smaller one can\'t carry the heaviest package') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>sorted list <input id="bsa" size="40" value="1 2 4 4 6 7 7 7 9 11 12 15"/></label>
  <label>x <input id="bsx" size="4" value="7"/></label>
  <button onClick="bsRun()">Search</button>
  <button onClick="bsStep(-1)">&larr;</button>
  <button onClick="bsStep(1)">&rarr;</button>
  BREAK_IT
  <div id="bsfig"></div>
  <p id="bsout"></p>
  <label>package weights <input id="bsw" size="30" value="3 2 2 4 1 4 7 2 5 1"/></label>
  <label>days <input id="bsd" size="3" value="3"/></label>
  <button onClick="bsCap()">How large a truck?</button>
  <p id="bscap"></p>
</div>'''.replace('BREAK_IT', break_it('bsbreak', 'bsRun()', 'else: lo <- mid + 1', 'else: lo <- mid'))
further = [
 '<li>The Art of Computer Programming, Volume 3: Sorting and Searching - Knuth (1973; second edition 1998), section 6.2.1, with the history of binary search.</li>',
 '<li>Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken - Bloch (2006), Google Research blog, the overflow.</li>',
 '<li>Programming Pearls - Bentley (1986), column 4, on writing binary search correctly.</li>',
]
page('binary-search/index.html', 'Binary Search on a Predicate', body, 'cores/binary-search.js', demo_js, demo_html, 'bsRun(); bsCap();', further)
