import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a class $18$ children play football and $15$ swim. Eight of them do both. How many do at least one of the two?</p>
<p>Not $33$. The eight stand on both lists, so you have counted them twice. Take them off once, and it is $25$.</p>
<p>That is all there is to it. You count too much, take off what was counted twice, and it is right. With more lists you go back and forth a few times more.</p>
<p>It gets useful when something is hard to count directly. How many numbers have no small divisor? How likely is it that nobody gets their own coat back? In both cases it is much easier to count the opposite.</p>
<p>I like it because you may make a mistake on purpose, and then you just put it right.</p>

<h3 id="each-element-once">Three Hobbies</h3>
<p>Now some of the children also make music. Here is what the lists say. "Football and swimming" are all who do both, no matter whether they make music too:</p>
<table class="steps words">
<thead><tr><th>list</th><th>children</th><th></th><th>so far</th></tr></thead>
<tbody>
<tr><td>football</td><td>18</td><td>add</td><td>18</td></tr>
<tr><td>swimming</td><td>15</td><td>add</td><td>33</td></tr>
<tr><td>music</td><td>12</td><td>add</td><td>45</td></tr>
<tr><td>football and swimming</td><td>8</td><td>take off</td><td>37</td></tr>
<tr><td>football and music</td><td>5</td><td>take off</td><td>32</td></tr>
<tr><td>swimming and music</td><td>4</td><td>take off</td><td>28</td></tr>
<tr><td>all three</td><td>2</td><td>add</td><td class="result">30</td></tr>
</tbody>
</table>
<p>So $30$ children do something. You can check it in the picture. There every child stands in one place only, and if you add up the seven numbers, you get $30$ as well:</p>
<img src="img/venn.svg" alt="three overlapping circles for football, swimming and music, with the number of children in each part: 7 only football, 5 only swimming, 5 only music, 6 football and swimming, 3 football and music, 2 swimming and music, and 2 all three"/>
<p>Why do you have to add the last ones again? Look at how often each child was counted:</p>
<table class="steps">
<thead><tr><th>hobbies</th><th>added</th><th>taken off</th><th>added</th><th>in the end</th></tr></thead>
<tbody>
<tr><td>one</td><td>1</td><td>0</td><td>0</td><td class="result">1</td></tr>
<tr><td>two</td><td>2</td><td>1</td><td>0</td><td class="result">1</td></tr>
<tr><td>three</td><td>3</td><td>3</td><td>1</td><td class="result">1</td></tr>
</tbody>
</table>
<p>Whoever does all three was added three times and taken off three times. They would be gone. So they come back once. <b>In the end every child counts exactly once.</b></p>
<p>With four hobbies you go on, single ones plus, pairs minus, triples plus, all four minus. It always comes out right.</p>

<h3 id="the-other-way-round">Count the Opposite</h3>
<p>If there are $32$ children in the class, two do nothing at all. You get them without asking for them. That is what this is used for most of the time.</p>
<p>How many numbers from $1$ to $100$ can be divided neither by $2$ nor by $3$ nor by $5$? It is hard to count them directly. But those that <em>can</em> be divided are easy. Every second one is even, that makes $50$. And whoever can be divided by $2$ and $3$ can be divided by $6$:</p>
<table class="steps">
<thead><tr><th>divided by</th><th>how many</th><th>left over</th></tr></thead>
<tbody>
<tr><td></td><td></td><td>100</td></tr>
<tr><td>2, 3, 5</td><td>50, 33, 20</td><td>−3</td></tr>
<tr><td>6, 10, 15</td><td>16, 10, 6</td><td>29</td></tr>
<tr><td>30</td><td>3</td><td class="result">26</td></tr>
</tbody>
</table>
<p>In between it says minus three. That doesn't matter. It only means that you have taken off too much, and the next row puts it right.</p>
<p>It works for large numbers just as well. Up to a million million you still only divide seven times.</p>

<h3 id="classic-counts">Four Coats</h3>
<p>Four guests take their coats in the dark. In how many ways can it happen that <em>nobody</em> has their own?</p>
<p>Altogether there are $4 \cdot 3 \cdot 2 \cdot 1 = 24$ ways. Now take off those where Ann has her own coat, or Bob, and so on. If one has the right coat, the other three can be mixed in $6$ ways. If two have, there are $2$ ways left:</p>
<table class="steps">
<thead><tr><th>the right coat</th><th>who</th><th>ways each</th><th>left over</th></tr></thead>
<tbody>
<tr><td></td><td></td><td></td><td>24</td></tr>
<tr><td>one</td><td>4</td><td>6</td><td>0</td></tr>
<tr><td>two</td><td>6 pairs</td><td>2</td><td>12</td></tr>
<tr><td>three</td><td>4 triples</td><td>1</td><td>8</td></tr>
<tr><td>all four</td><td>1</td><td>1</td><td class="result">9</td></tr>
</tbody>
</table>
<p>So $9$ of $24$, or $37.5$ percent. The strange thing is that it stays like that. With ten guests or a thousand, it is always about $37$ percent.</p>
<p>In the same way you can count how often three dice show ten together, or in how many ways presents can be given out so that no child gets nothing.</p>

<h3 id="colouring">Three Exam Days</h3>
<p>Nobody should have two exams on one day. Are three days enough? Give each day a colour. Then two exams with a pupil in common need different colours. This, too, can be answered by counting the opposite. You count how often exams are left over without a day.</p>
<p>It sounds like a detour, but for the worst cases no way is known that is much quicker. With $19$ exams it took my browser $0.16$ seconds. You can try it below.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many lists you have, and on what you want to know:</p>
<ul>
<li><b>Few lists, and for each group you know quickly how many are on all of them.</b> Take this.</li>
<li><b>More than about 25 lists.</b> Then there are too many groups. If the groups of the same size are equally large, as with the coats, you still need only one step for each size.</li>
<li><b>Sums of rectangles in a table.</b> That is the same idea with two directions. See <a href="../prefix-sums/index.html">sums prepared in advance</a>.</li>
<li><b>You need the answer for every group at once.</b> See <a href="../subset-convolution/index.html">all groups in one go</a>.</li>
<li><b>About is enough.</b> Then draw lots and count. See <a href="../monte-carlo/index.html">guessing with chance</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>"Football and swimming" is more than "only football and swimming".</b> The two who do all three belong to it as well. If your lists leave them out, the result is wrong.</p>
<p><b>It gets a lot very fast.</b> With each new list there are twice as many groups, at ten lists already $1{,}023$.</p>
<p><b>Don't stop too early.</b> After the single lists you have too much, after the pairs too little, and so on. Still, that is useful. The right answer always lies between the last two.</p>
<p><b>Large numbers.</b> In between the sums can be much larger than the result. Use whole numbers, not rounded ones.</p>
<p>Abraham de Moivre and others used it in the 18th century. In books it is called the principle of inclusion and exclusion, and permutations with nobody in their own place are derangements.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>on_at_least_one(lists) {
  total <- 0
  for each group of lists, but not the empty one {
    n <- how many are on all lists of the group
    if the group has 1, 3, 5, ... lists
      total <- total + n
    else
      total <- total - n
  }
  return total
}

on_none(all, lists) {
  return all - on_at_least_one(lists)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>In the first part you count the numbers up to $N$ that have no divisor in common with $m$. For $N = 100$ and $m = 30$ it is the example from above. In the second part you see how few days are enough for the exams. Two letters or numbers with a line between them are two exams with a pupil in common.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function ieCoprime() {
    const N = Math.floor(Number(document.getElementById('ien').value)), m = Math.floor(Number(document.getElementById('iem').value)), out = document.getElementById('ieout');
    if (!(N >= 1 && N <= 1e15 && m >= 1 && m <= 1e12)) { out.textContent = 'N goes from 1 to 10^15, and m from 1 to 10^12.'; return; }
    const ps = distinctPrimes(m), terms = [];
    for (let mask = 0; mask < 1 << ps.length; mask++) { let prod = 1, k = 0; ps.forEach((p, i) => { if (mask >> i & 1) { prod *= p; k++; } }); terms.push([k % 2 ? -1 : 1, prod, Math.floor(N / prod)]); }
    terms.sort((a, b) => a[1] - b[1]);
    const total = coprimeUpTo(N, m), show = terms.slice(0, 16);
    out.innerHTML = '<p>' + m.toLocaleString('en-US') + ' can be divided by ' + (ps.join(', ') || 'no prime') + '. So there ' + (terms.length === 1 ? 'is one group' : 'are ' + terms.length + ' groups') + ':</p><p style="font-size: 0.9em;">' +
        show.map(([s, p, c], i) => (i ? (s > 0 ? ' + ' : ' − ') : '') + '⌊' + N.toLocaleString('en-US') + (p > 1 ? '/' + p.toLocaleString('en-US') : '') + '⌋').join('') + (terms.length > show.length ? ' …' : '') + '</p><p>= ' +
        show.map(([s, p, c], i) => (i ? (s > 0 ? ' + ' : ' − ') : '') + c.toLocaleString('en-US')).join('') + (terms.length > show.length ? ' …' : '') + ' = <b>' + total.toLocaleString('en-US') + '</b> numbers up to ' + N.toLocaleString('en-US') + ' without a divisor of ' + m.toLocaleString('en-US') + '.</p>';
}
function ieColour() {
    const { names, E } = gdParse(document.getElementById('iegraph').value, false), out = document.getElementById('iegout'), n = names.length;
    if (!n || n > 18) { out.textContent = 'Write two exams with a pupil in common as "u v", with commas between the pairs, at most 18 exams.'; return; }
    const e2 = E.filter(([u, v]) => u !== v), t0 = performance.now(), chi = chromaticNumber(n, e2), ms = performance.now() - t0;
    // one colouring with chi colours, found greedily by backtracking for the picture
    const col = new Int32Array(n).fill(-1), adj = Array.from({ length: n }, () => []); e2.forEach(([u, v]) => { adj[u].push(v); adj[v].push(u); });
    const go = v => { if (v === n) return true; for (let c = 0; c < chi; c++) if (adj[v].every(w => col[w] !== c)) { col[v] = c; if (go(v + 1)) return true; } col[v] = -1; return false; };
    go(0);
    const loops = E.length - e2.length;
    out.innerHTML = gdDraw(names, e2, { edgeColor: () => 'gray', nodeStroke: v => GD_PALETTE[col[v] % GD_PALETTE.length] }) +
        '<p>' + chi + ' day' + (chi === 1 ? ' is' : 's are') + ' enough' + (chi > 1 ? ', and ' + (chi - 1) + (chi === 2 ? ' is' : ' are') + ' not' : '') + '. For each try ' + (1 << n).toLocaleString('en-US') + ' groups were counted, in ' + ms.toFixed(0) + ' thousandths of a second altogether.' + (loops ? ' An exam paired with itself was left out.' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>N <input id="ien" value="100" size="12"/></label> <label>m <input id="iem" value="30" size="12"/></label>
  <button onClick="ieCoprime()">Count</button>
  <div id="ieout"></div>
  <textarea id="iegraph" rows="3" cols="60">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea><br/>
  <button onClick="ieColour()">How many days?</button>
  <button onClick="document.getElementById('iegraph').value='a b, b c, c d, d a, a c, b d, e a, e b';ieColour()">Four that all touch</button>
  <div id="iegout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/070683933">Set Partitioning via Inclusion-Exclusion</a> - Björklund, Husfeldt and Koivisto (2009), colouring and covering in 2^n steps.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF00531932">On the Foundations of Combinatorial Theory I: Theory of Möbius Functions</a> - Rota (1964), inclusion-exclusion on any partial order.</li>',
]
page('inclusion-exclusion/index.html', 'Inclusion-Exclusion', body, 'cores/inclusion-exclusion.js', demo_js, demo_html, 'ieCoprime(); ieColour();', further)
