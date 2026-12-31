import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In an emergency room the most urgent patient goes first. New people keep
arriving. Do you sort the whole waiting room each time? You don't need to. You
only have to know who is next, and a heap keeps exactly that much order and no
more.</p>
<p>Programs have such waiting rooms everywhere. Which town does a route planner look at next? Which timer goes off first? Which of the
half-finished files is merged next? You put things in, in any order, and always take the most urgent one out.</p>
<p>J. W. J. Williams described the heap in 1964, and Robert Floyd made it faster in the same year.</p>
<p>I like it because the whole tree lives in a plain row of numbers. You find your way with two small sums.</p>

<h3 id="six-patients">Six Patients</h3>
<p>Everybody gets a number, the minutes that they can wait. A small number is urgent. There is one rule. <b>Nobody stands below somebody who is less
urgent.</b> Whoever has the smallest number is then at the top.</p>
<p>A new patient goes to the end, at the bottom. If the one above can wait longer, the two change places. Go on until the rule is right again.
Six people come, one after the other:</p>
<table class="steps">
<thead><tr><th>comes</th><th>climbs past</th><th>the row</th></tr></thead>
<tbody>
<tr><td>4</td><td></td><td>4</td></tr>
<tr><td>2</td><td>4</td><td>2 4</td></tr>
<tr><td>7</td><td></td><td>2 4 7</td></tr>
<tr><td>1</td><td>4 and 2</td><td class="result">1 2 7 4</td></tr>
<tr><td>5</td><td></td><td>1 2 7 4 5</td></tr>
<tr><td>6</td><td>7</td><td>1 2 6 4 5 7</td></tr>
</tbody>
</table>
<p>Here is how the $1$ gets to the top:</p>
<img src="img/climb.svg" alt="three small trees: first 2 at the top, 4 and 7 below it, and the new 1 below the 4; then the 1 has changed places with the 4; then it has changed places with the 2 and is at the top" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>The row isn't sorted.</b> $6$ comes before $4$ and $5$. That is all right, because nobody has asked who is third or fourth. By not answering that,
you save most of the work.</p>

<h3 id="sift-up-and-sift-down">The Next One, Please</h3>
<p>The $1$ is called in, and the top is empty. Put the last one there, the $7$. It surely isn't right at the top, so it sinks. It changes places with
the more urgent of the two below, until the rule is right again:</p>
<img src="img/leave.svg" alt="three small trees: after 1 has left, 7 is at the top with 2 and 6 below it and 4 and 5 below the 2; then the 2 has moved up and the 7 is below it; then the 4 has moved up and the 7 is at the bottom" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>Why the more urgent of the two?</b> If the $6$ went up, it would stand above the $2$. That breaks the rule at once.</p>
<p><b>Why the last one?</b> It leaves no gap. If you only moved the others up, there would soon be holes in the tree.</p>

<h3 id="the-array-layout">A Tree in a Row</h3>
<p>You don't need a tree with pointers. Write the levels one after the other, from the top to the bottom: $1, 2, 6, 4, 5, 7$. The places count
from $0$. Now you find everybody with a small sum:</p>
<ul>
<li>Below place $i$ are the places $2i + 1$ and $2i + 2$. The $2$ is at place $1$, so the $4$ and the $5$ below it are at $3$ and $4$.</li>
<li>Above place $i$ is half of $i - 1$, rounded down. The $7$ is at place $5$, and above it is place $2$, the $6$.</li>
</ul>
<p>There are no gaps, because people come and go only at the end.</p>

<h3 id="how-much-work-is-it">How Much Work Is It?</h3>
<p>Every level has twice as many places as the one above. So six patients need three levels, a thousand need ten, and a million need $20$. Whoever
climbs or sinks passes each level at most once.</p>
<p><b>Compare that with the obvious ways.</b> A million people are waiting, and one more comes. If you keep them sorted, you have to move half a
million of them on average. If you don't sort at all, you have to look at a million to find the next one. In a heap one comes and one goes
with about $40$ comparisons, most of them on the way down.</p>
<p>In general both take $O(\log n)$ steps, and it takes none to see who is next.</p>

<h3 id="building-a-heap-in-linear-time">The Whole Room at Once</h3>
<p>The six are here already when you open, in the row $4, 2, 7, 1, 5, 6$. You could let them in one by one. It is faster to leave them where they are
and to repair the tree from below. The last three have nobody below them. So begin with the third, and let each one sink:</p>
<table class="steps">
<thead><tr><th>sinks</th><th>below</th><th>the row</th></tr></thead>
<tbody>
<tr><td></td><td></td><td>4 2 7 1 5 6</td></tr>
<tr><td>7</td><td>6</td><td>4 2 6 1 5 7</td></tr>
<tr><td>2</td><td>1</td><td>4 1 6 2 5 7</td></tr>
<tr><td>4</td><td>1 and 2</td><td class="result">1 2 6 4 5 7</td></tr>
</tbody>
</table>
<p><b>Why is this faster?</b> Half of the people are at the very bottom and don't move at all. A quarter can sink by one level, and an eighth by two. Only
one can sink all the way. If they come in one by one, it is the other way round. Most start at the bottom, and each may have to climb to the
top.</p>
<p>With $65{,}536$ numbers in the worst order it took $131{,}040$ comparisons like this and $917{,}522$ one by one. So the whole heap takes only
$O(n)$.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Think of a company in which every boss is better than the two people below. Nobody compares the staff of different bosses. So you don't know who is
fifth, but you do know who is first.</p>
<p>When the boss at the top leaves, the better of the two deputies moves up. Then the better of that deputy's people moves up, and so on. Only one person
on each level changes desks. The last desk goes to whoever was hired last:</p>
<img src="img/promotion.svg" alt="the heap 1, 4, 2, 7, 5, 6, 9, 8, 10, 12 drawn as a tree; the root 1 leaves, 2 moves up into its place and 6 into 2's place, and 12, the last item, takes the empty position" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="what-heaps-are-used-for">What It Is Good For</h3>
<p>Take a heap whenever you need the smallest again and again while new ones arrive:</p>
<ul>
<li><b>The ten best of a million.</b> Keep a heap with ten, the worst of them at the top. Whoever comes has to beat only that one. You never store
more than ten. <a href="../weighted-reservoir/index.html">Weighted Reservoir Sampling</a> does this.</li>
<li><b>Always the nearest.</b> <a href="../dijkstra/index.html">Dijkstra's Algorithm</a> takes the next town from a heap, and
<a href="../huffman-coding/index.html">Huffman Coding</a> the two lightest trees.</li>
<li><b>Merge many sorted files.</b> Put the first line of each file into a heap. Take the smallest, and put in the next line of the same file.</li>
<li><b>Sort.</b> Put everything in, and take it out again. This is heapsort. It needs no extra memory and never has a bad day, but usually
other methods are faster.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Which end is up?</b> Some libraries give you the smallest first, as Python does, and others the largest, as C++ does. If yours is the wrong way round,
put in the numbers with a minus.</p>
<p><b>Two are equally urgent.</b> A heap doesn't know who came first. If that matters, use pairs of the urgency and a counter.</p>
<p><b>Somebody gets worse while waiting.</b> You can't just change the number, because then the rule is broken. Let them climb from where they are. For
that you must know where they are, so an indexed heap keeps a list of everybody's place. Or put them in a second time, and ignore the old
entry when it comes out.</p>
<p><b>You want to put two heaps together.</b> This heap can't do it quickly. <a href="../skew-heap/index.html">Skew Heaps</a> can. And for a million
timers, most of which are cancelled, <a href="../timing-wheels/index.html">Hierarchical Timing Wheels</a> are faster still.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a[0] is the most urgent; n is how many there are
above(i) = (i - 1) / 2, rounded down

push(x) {
  i <- n
  n <- n + 1
  while i > 0 and x < a[above(i)] {
    a[i] <- a[above(i)]
    i <- above(i)
  }
  a[i] <- x
}

pop() {
  top <- a[0]
  n <- n - 1
  sink(a[n], 0)
  return top
}

# put x at place i, or further down
sink(x, i) {
  while there is a place below i {
    c <- the smaller of a[2i + 1] and a[2i + 2]
    if c >= x: break
    a[i] <- c
    i <- the place of c
  }
  a[i] <- x
}

# the whole room at once
build(a) {
  for i from n / 2 - 1 down to 0: sink(a[i], i)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the six patients. Let another one in, or call the next. Whoever climbs or sinks leaves a red
trail.</p>
'''
demo_js = ESC + r'''

let bhH = null, bhLast = [], bhMsg = '';
function bhNums(id) { return document.getElementById(id).value.split(/[\s,]+/).filter(Boolean).map(Number); }
function bhHeapify() {
    const a = bhNums('bha');
    if (a.some(v => !isFinite(v))) { document.getElementById('bhout').textContent = 'Numbers only.'; return; }
    if (a.length > 31) { document.getElementById('bhout').textContent = 'At most 31 numbers, five levels, so the tree fits.'; return; }
    let c = 0; bhH = new BinaryHeap((x, y) => { c++; return x < y; }, a); bhLast = [];
    bhMsg = 'The rule is right for all ' + a.length + ' after ' + c + ' comparisons.';
    bhDraw();
}
function bhPush() {
    const x = bhNums('bhx')[0], out = document.getElementById('bhout');
    if (!bhH) bhHeapify();
    if (!isFinite(x)) { out.textContent = 'Push a number.'; return; }
    if (bhH.size >= 31) { bhMsg = 'The heap is full for drawing: 31 numbers.'; bhDraw(); return; }
    bhH.trace = []; bhH.push(x); bhLast = bhH.trace; bhH.trace = null;
    bhMsg = x + ' came in at place ' + bhLast[0] + (bhLast.length > 1 ? ' and climbed ' + (bhLast.length - 1) + ' level' + (bhLast.length === 2 ? '' : 's') + ' to place ' + bhLast[bhLast.length - 1] : ' and stays there') + '.';
    bhDraw();
}
function bhPop() {
    if (!bhH) bhHeapify();
    if (!bhH.size) { bhMsg = 'The heap is empty.'; bhLast = []; bhDraw(); return; }
    const moved = bhH.a[bhH.size - 1];
    bhH.trace = []; const top = bhH.pop(); bhLast = bhH.trace; bhH.trace = null;
    bhMsg = top + ' was called in. ' + (bhH.size ? 'The last one, ' + moved + ', went to the top' + (bhLast.length > 1 ? ' and sank ' + (bhLast.length - 1) + ' level' + (bhLast.length === 2 ? '' : 's') + ' to place ' + bhLast[bhLast.length - 1] : ' and stays there') + '.' : 'Nobody is left.');
    bhDraw();
}
function bhDraw() {
    const a = bhH.a, n = a.length, on = new Set(bhLast), W = 560, C = Math.min(40, (W - 40) / Math.max(1, n));
    const pos = j => { const d = Math.floor(Math.log2(j + 1)), k = j + 1 - (1 << d); return [20 + (k + 0.5) * (W - 40) / (1 << d), 24 + d * 56]; };
    const depth = n ? Math.floor(Math.log2(n)) + 1 : 0, top = 24 + depth * 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (top + 50) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let j = 1; j < n; j++) {
        const [x1, y1] = pos((j - 1) >> 1), [x2, y2] = pos(j), hot = on.has(j) && on.has((j - 1) >> 1);
        svg += '<line x1="' + x1 + '" y1="' + (y1 + 14) + '" x2="' + x2 + '" y2="' + (y2 - 14) + '" stroke="' + (hot ? 'red' : 'black') + '" stroke-width="' + (hot ? 2 : 1) + '"/>';
    }
    const r = n > 15 ? 11 : 14, fs = n > 15 ? 10 : 12;
    for (let j = 0; j < n; j++) {
        const [x, y] = pos(j);
        svg += '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (on.has(j) ? 'red' : 'black') + '" stroke-width="' + (on.has(j) ? 2 : 1) + '"/><text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="' + fs + '" fill="black">' + a[j] + '</text>';
    }
    for (let j = 0; j < n; j++) {
        const X = 20 + j * C;
        svg += '<rect x="' + X + '" y="' + top + '" width="' + (C - 2) + '" height="22" fill="none" stroke="' + (on.has(j) ? 'red' : 'gray') + '" stroke-width="' + (on.has(j) ? 2 : 1) + '"/><text x="' + (X + C / 2 - 1) + '" y="' + (top + 15) + '" text-anchor="middle" font-size="' + Math.min(12, C / 2.4) + '" fill="currentColor">' + a[j] + '</text><text x="' + (X + C / 2 - 1) + '" y="' + (top + 36) + '" text-anchor="middle" font-size="8" fill="gray">' + j + '</text>';
    }
    document.getElementById('bhfig').innerHTML = svg + '</svg>';
    document.getElementById('bhout').textContent = bhMsg + (n ? ' Next is ' + a[0] + '.' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input id="bha" size="40" value="4 2 7 1 5 6"/></label>
  <button onClick="bhHeapify()">The whole room at once</button><br/>
  <label>number <input id="bhx" size="4" value="3"/></label>
  <button onClick="bhPush()">Comes in</button>
  <button onClick="bhPop()">Next, please</button>
  <div id="bhfig"></div>
  <p id="bhout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/512274.3734138">Algorithm 232: Heapsort</a> - Williams (1964), the heap and heapsort.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/355588.365103">Algorithm 245: Treesort 3</a> - Floyd (1964), building the heap bottom up in linear time.</li>',
 '<li>The Art of Computer Programming, Volume 3: Sorting and Searching - Knuth (1973; second edition 1998), section 5.2.3, heapsort and priority queues.</li>',
]
page('binary-heap/index.html', 'Binary Heaps', body, 'cores/binary-heap.js', demo_js, demo_html, 'bhHeapify();', further)
