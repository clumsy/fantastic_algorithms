import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A boss gets a job of size $8$. She cuts it into two halves, gives each half
to a helper, and puts the two results together at the end. Each helper does the
same with two helpers of their own, until the jobs have size $1$. Who does most
of the work: the boss, the people at the bottom, or every level equally?</p>
<p>In this firm, every level does the same amount. If everybody had three
helpers, most of the work would be at the bottom. And if putting the results
together were much harder, the boss alone would do about half of everything.
There are only these three answers, and a single number tells you which one it
is.</p>
<p>Programs that call themselves on smaller parts work like such a firm. An
equation for the time they take is called a recurrence, and the rule that solves
most of them is the <em>master theorem</em>. You need it for
<a href="../counting-inversions/index.html">Counting Inversions</a>,
<a href="../closest-pair/index.html">Closest Pair of Points</a>,
<a href="../karatsuba/index.html">Karatsuba Multiplication</a>,
<a href="../fft/index.html">Fast Fourier Transform</a> and
<a href="../van-emde-boas/index.html">van Emde Boas Trees</a>.</p>
<p>Jon Bentley, Dorothea Haken and James Saxe stated it in this general form in
1980. The textbook by Cormen, Leiserson and Rivest made it standard as the
"master method".</p>
<p>I like it because one picture of the firm explains all three cases.</p>

<h3 id="the-work-on-each-level">The Work on Each Level</h3>
<p>Say that cutting up a job and putting the results together takes as many hours
as the job is large: $8$ hours for a job of size $8$, and $4$ hours for one of
size $4$. A job of size $1$ takes $1$ hour and is not cut any more. Add up the
hours level by level:</p>
<table class="steps">
<thead><tr><th>level</th><th>jobs</th><th>size</th><th>hours together</th></tr></thead>
<tbody>
<tr><td>boss</td><td>1</td><td>8</td><td class="result">8</td></tr>
<tr><td>helpers</td><td>2</td><td>4</td><td class="result">8</td></tr>
<tr><td>their helpers</td><td>4</td><td>2</td><td class="result">8</td></tr>
<tr><td>bottom</td><td>8</td><td>1</td><td class="result">8</td></tr>
</tbody>
</table>
<p>From one level to the next there are twice as many jobs, but each is half as
large. So every level takes $8$ hours. There are $4$ levels, and the whole job
takes $4 \cdot 8 = 32$ hours.</p>
<p>Now look at two other firms. In the second one, everybody has three helpers,
and each of them still gets a job of half the size. In the third one, everybody
has two helpers again, but the work is harder: a job takes its size times its size
in hours, so $64$ hours for size $8$ and $16$ hours for size $4$.</p>
<img src="img/levels.svg" alt="the hours of each level for a job of size 8 in three firms, drawn as bars. Two helpers: 1 job of 8 hours, 2 of 4, 4 of 2 and 8 of 1, so 8 hours on every level and 32 in all. Three helpers: 8, 12, 18 and 27 hours, 65 in all. Two helpers and harder work: 64, 32, 16 and 8 hours, 120 in all" style="display: block; width: 72%; margin: 2em auto;"/>
<p>In the second firm there are $3$ jobs of $4$ hours, then $9$ of $2$ hours and $27$ of $1$
hour. The levels grow, and the bottom does the most. In the third firm there are $2$ jobs of
$16$ hours, then $4$ of $4$ hours and $8$ of $1$ hour. The levels shrink, and the boss does
the most.</p>

<h3 id="one-number-decides">One Number Decides</h3>
<p>Go down one level in the second firm. There are $3$ times as many jobs, and each
takes half as long. So the whole level takes $3 \cdot \frac12 = 1.5$ times as long
as the one above. In the first firm this factor is $2 \cdot \frac12 = 1$, and all
levels are equal. In the third firm a job of half the size takes only a quarter of
the time, so the factor is $2 \cdot \frac14 = \frac12$.</p>
<p>For a job of size $8$ the three firms take $32$, $65$ and $120$ hours. Give them a job of
size $1{,}048{,}576$, which can be halved $20$ times, and they are worlds apart:</p>
<table class="steps">
<thead><tr><th>firm</th><th>factor</th><th>all hours</th><th>largest level</th></tr></thead>
<tbody>
<tr><td>first</td><td>1</td><td>22 million</td><td>1 million</td></tr>
<tr><td>second</td><td>1.5</td><td>10.5 billion</td><td>3.5 billion</td></tr>
<tr><td>third</td><td>½</td><td>2.2 trillion</td><td>1.1 trillion</td></tr>
</tbody>
</table>
<p>When the levels grow or shrink by a fixed factor, the largest one decides. In
the third firm that is the boss. All the other levels together only double her hours,
because $\frac12 + \frac14 + \frac18 + \dots$ never gets past $1$. In the second firm it
is the bottom, and all hours together are three times as many. So if you want to know how the time grows with the
size, the largest level is all you have to look at.</p>
<p>In the first firm no level is larger than the others. There you have to count
them: $21 \cdot 1{,}048{,}576$ hours are $22$ million.</p>

<h3 id="the-master-theorem">The Master Theorem</h3>
<p>Now that rule gets its names. An algorithm cuts a
problem of size $n$ into $a$ parts of size $n/b$, and its own work on it takes
$n^d$ steps:
$$T(n) = a\,T(n/b) + n^d. \tag{1}$$
In the first firm $a = 2$, $b = 2$ and $d = 1$. The second has $a = 3$, and the
third has $d = 2$.</p>
<p>One level down there are $a$ times as many problems, and each takes $1/b^d$ of
the time. So the number that decides is $a / b^d$:</p>
<table class="steps">
<thead><tr><th>$a / b^d$</th><th>most work</th><th>$T(n)$ grows like</th></tr></thead>
<tbody>
<tr><td>above 1</td><td>at the bottom</td><td class="result">$n^{\log_b a}$</td></tr>
<tr><td>exactly 1</td><td>on every level</td><td class="result">$n^d \log n$</td></tr>
<tr><td>below 1</td><td>at the top</td><td class="result">$n^d$</td></tr>
</tbody>
</table>
<p>The last line is the work at the top alone. The middle one is that same work on
every level, and there are about $\log_b n$ levels.</p>
<p><b>Where the strange exponent comes from.</b> The first line counts the jobs at
the bottom. In the second firm, a job of twice the size has one more level, and so
three times as many jobs at the bottom. Which power of $n$ gets three times as large
when $n$ doubles? It is $n^{1.585}$, because $2^{1.585} = 3$. This exponent is what
$\log_2 3$ means. In general it is $\log_b a$. For $n = 1{,}000$ that makes about
$57{,}000$ steps, where $n^2$ would make a million.</p>

<h3 id="reading-a-recurrence">Reading a Recurrence</h3>
<p>So you can tell the time of an algorithm from its number of helpers $a$ and its own
work $n^d$. All of these cut their problem into halves, so $b = 2$:</p>
<table class="steps">
<thead><tr><th></th><th>$a$</th><th>$n^d$</th><th>$a / b^d$</th><th>time</th></tr></thead>
<tbody>
<tr><td>merge sort</td><td>2</td><td>$n$</td><td>1</td><td class="result">$n \log n$</td></tr>
<tr><td>binary search</td><td>1</td><td>1</td><td>1</td><td class="result">$\log n$</td></tr>
<tr><td>Karatsuba</td><td>3</td><td>$n$</td><td>3/2</td><td class="result">$n^{1.585}$</td></tr>
<tr><td>Strassen</td><td>7</td><td>$n^2$</td><td>7/4</td><td class="result">$n^{2.807}$</td></tr>
<tr><td>quickselect</td><td>1</td><td>$n$</td><td>1/2</td><td class="result">$n$</td></tr>
</tbody>
</table>
<p>Merge sort is the first firm, $T(n) = 2T(n/2) + n$. Counting inversions, the closest
pair and the fast Fourier transform have the same recurrence, so they take $n \log n$
steps too. On $65{,}536$ random keys, merge sort made $965{,}687$ comparisons, and
$n \log_2 n$ is $1{,}048{,}576$.</p>
<p>Binary search has a single helper, and its own work is one look, however long the
list is. So $d = 0$ and the factor is $1$: one look on each level, and $20$ levels for
a list of a million.</p>
<p>Karatsuba is the second firm. It multiplies two long numbers with $3$ products of
half the length instead of $4$. With $4$ the factor would be $2$ and the time $n^2$.
Strassen saves one of $8$ products of matrices in the same way. Quickselect looks at
everything once and goes on with one half, if it chooses its pivots well. Then all
the later rounds together cost no more than the first.</p>

<h3 id="what-the-rule-leaves-out">What the Rule Leaves Out</h3>
<p>The work at the top need not be a power of $n$. For any cost $f(n)$, compare it
with the number of jobs at the bottom, $n^c$ with $c = \log_b a$:</p>
<ul>
<li><b>Most work at the bottom.</b> If $f(n)$ is smaller by some power of $n$, that is
$f(n) = O(n^{c - \epsilon})$ for some $\epsilon &gt; 0$, then $T(n) = \Theta(n^c)$.</li>
<li><b>Every level alike.</b> If $f(n) = \Theta(n^c \log^k n)$ with $k \ge 0$, then
$T(n) = \Theta(n^c \log^{k+1} n)$. For instance, $2T(n/2) + n \log n$ gives
$n \log^2 n$.</li>
<li><b>Most work at the top.</b> If $f(n)$ is larger by some power of $n$, that is
$f(n) = \Omega(n^{c + \epsilon})$, and the levels really shrink,
$a f(n/b) \le q f(n)$ for some $q &lt; 1$, then $T(n) = \Theta(f(n))$.</li>
</ul>
<p>There are gaps between these cases. Take $2T(n/2) + n / \log n$ for a job of size
$1{,}024$. From the bottom up, the levels cost $1024$, then $1024/1$, $1024/2$,
$1024/3$ and so on. They shrink, but slower and slower. This is the harmonic series, and
it gives $T(n) = \Theta(n \log \log n)$.</p>
<p>And what if the parts have different sizes, as in $T(n/3) + T(2n/3) + n$? Draw the
firm again. A job of size $81$ is cut into $27$ and $54$, which is $81$ together, and
the next level makes $9 + 18 + 18 + 36 = 81$ again. So no level costs more than $n$.
There are $O(\log n)$ levels, since even the larger part is a third smaller each time.
That makes $\Theta(n \log n)$. The Akra-Bazzi theorem solves all recurrences of this
kind.</p>

<h3 id="halving-the-bits">Halving the Bits</h3>
<p>A van Emde Boas tree stores keys of $32$ bits. To find one, it splits the key into
two halves of $16$ bits and goes on with only one of them. The bits left are $32, 16, 8,
4, 2, 1$, so it needs $6$ steps. For keys of $m$ bits this is $S(m) = S(m/2) + 1$, the
recurrence of binary search, and it gives $\log m$.</p>
<p>In books you find it written with the number of possible keys, $U = 2^m$. Half as
many bits means $\sqrt U$ keys instead of $U$, so it reads
$T(U) = T(\sqrt U) + O(1)$. That looks as if the theorem didn't fit. Count in bits
instead, and it does. The answer is $\log m = \log \log U$.</p>
<p>If the tree had to go on with both halves, the steps would double on every level:
$1 + 2 + 4 + 8 + 16 + 32 = 63$ instead of $6$. That is why it goes to some trouble to
need only one.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># solves T(n) = a T(n/b) + n^d log^k n, for k >= 0
master(a, b, d, k) {
  factor <- a / b^d
  # most work at the bottom
  if factor > 1: return n^(log_b a)
  # every level alike
  if factor = 1: return n^d log^(k+1) n
  # most work at the top
  return n^d log^k n
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose an algorithm or type a recurrence of your own. The bars show how much work
each level does, for a problem of up to size $4{,}096$. The last line divides the exact
$T(n)$ by the predicted growth. If the prediction is right, the result settles down
while $n$ grows.</p>
'''
demo_js = ESC + r'''

function mtRun() {
    const v = id => +document.getElementById(id).value, a = v('mta'), b = v('mtb'), d = v('mtd'), k = v('mtk'), out = document.getElementById('mtout');
    if (!(a >= 1) || !(b > 1) || !(d >= 0) || !(k >= 0) || !Number.isInteger(k)) { out.textContent = 'Use a ≥ 1, b > 1, d ≥ 0 and a whole k ≥ 0.'; return; }
    const g = masterTheorem(a, b, d, k), m = Math.max(2, Math.min(12, Math.floor(Math.log(4096) / Math.log(b)))), r = evalRecurrence(a, b, d, k, m);
    const W = 430, top = Math.max(...r.levels), factor = a / Math.pow(b, d), about = k ? 'about ' : '',
        names = ['', 'so most of the work is at the bottom', 'so every level counts alike', 'so most of the work is at the top'];
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (r.levels.length * 20 + 10) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    r.levels.forEach((c, i) => {
        const w = Math.max(1.5, 250 * c / top), leaf = i === r.levels.length - 1;
        svg += '<text x="56" y="' + (i * 20 + 18) + '" text-anchor="end" font-size="13" fill="gray">' + (leaf ? 'bottom' : i ? 'level ' + i : 'top') + '</text><rect x="' + (64 + (250 - w) / 2) + '" y="' + (i * 20 + 6) + '" width="' + w + '" height="15" fill="' + (leaf ? 'red' : 'blue') + '" fill-opacity="0.2" stroke="' + (leaf ? 'red' : 'blue') + '"/><text x="322" y="' + (i * 20 + 18) + '" font-size="13" fill="gray">' + (c >= 1e6 ? c.toExponential(2) : +c.toFixed(1)) + '</text>';
    });
    document.getElementById('mtfig').innerHTML = svg + '</svg>';
    const rows = [4, 8, 16, 32].map(mm => Math.round(mm * Math.log(2) / Math.log(b))).filter((x, i, s) => x > 0 && s.indexOf(x) === i).map(mm => { const e = evalRecurrence(a, b, d, k, mm); return 'n = ' + b + '<sup>' + mm + '</sup>: ' + (e.T / growthOf(g, e.n)).toFixed(3); });
    out.innerHTML = 'Each level takes ' + about + (g.kase === 2 ? '' : +factor.toFixed(3) + ' times ') + 'as long as the one above, ' + names[g.kase] + '. <b>T(n) = ' + g.text.replace(/\^([\d.]+)/g, '<sup>$1</sup>') + '</b>.<br/>The bars are for n = ' + b + '<sup>' + m + '</sup> = ' + r.n + ', total ' + +r.T.toFixed(1) + '.<br/>' + 'T(n) divided by the prediction, for ' + rows.join('; ') + '.';
}
function mtSet(a, b, d, k) { [['mta', a], ['mtb', b], ['mtd', d], ['mtk', k]].forEach(([id, x]) => document.getElementById(id).value = x); mtRun(); }
'''
demo_html = r'''
<div id="demo">
  T(n) = <input id="mta" size="2" value="3"/> T(n / <input id="mtb" size="2" value="2"/>) + n^<input id="mtd" size="2" value="1"/> log^<input id="mtk" size="2" value="0"/> n
  <button onClick="mtRun()">Solve</button><br/>
  <button onClick="mtSet(2, 2, 1, 0)">Merge sort</button>
  <button onClick="mtSet(1, 2, 0, 0)">Binary search</button>
  <button onClick="mtSet(3, 2, 1, 0)">Karatsuba</button>
  <button onClick="mtSet(7, 2, 2, 0)">Strassen</button>
  <button onClick="mtSet(1, 2, 1, 0)">Quickselect, good pivots</button>
  <button onClick="mtSet(2, 2, 1, 1)">Merge-sort tree</button>
  <div id="mtfig"></div>
  <p id="mtout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1008861.1008865">A General Method for Solving Divide-and-Conquer Recurrences</a> - Bentley, Haken and Saxe (1980), SIGACT News.</li>',
 '<li><a rel="external" href="https://doi.org/10.1023/A:1018373005182">On the Solution of Linear Recurrence Equations</a> - Akra and Bazzi (1998), uneven splits.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 4, the master theorem and recursion trees.</li>',
]
page('master-theorem/index.html', 'Divide-and-Conquer Recurrences', body, 'cores/master-theorem.js', demo_js, demo_html, 'mtRun();', further)
