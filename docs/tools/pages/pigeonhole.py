import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In London there are two people with exactly the same number of hairs on their heads. How
can one know that without counting? Nobody has more than a few hundred thousand hairs, and
London has nine million people. There are not enough numbers for everyone to have their
own.</p>
<p>This post describes the pigeonhole principle, "if $n + 1$ items go into
$n$ boxes, some box gets two", and its probabilistic version, the
birthday paradox: random items start colliding after only about
$\sqrt{n}$ of them.</p>
<p>Dirichlet used the first in 1834 and called it the
drawer principle. Richard von Mises posed the birthday problem in 1939.
The principle tells you a repeat exists; an algorithm finds it, often in
linear time.</p>
<p><a href="../cycle-detection/index.html">Floyd's and Brent's Cycle Detection</a>
rests on the first, since a function on a finite set must eventually
revisit a value, and <a href="../pollard-rho/index.html">Pollard's Rho</a> rests on the second. In <a href="../top-trading-cycles/index.html">Top Trading Cycles</a> it guarantees that a cycle of trades always exists.</p>
<p>I
like both because an argument that only counts can still point straight
at the answer.</p>

<h3 id="a-guaranteed-repeat">A Guaranteed Repeat</h3>
<p>Take any $n$ integers. Some non-empty run of consecutive ones has a
sum divisible by $n$. The prefix sums of <a href="../prefix-sums/index.html">Prefix Sums and Difference Arrays</a>, $P_0 = 0, P_1, \ldots, P_n$ are $n + 1$ numbers, and modulo $n$
they have only $n$ possible remainders, so two of them, $P_l$ and $P_r$,
are equal mod $n$. The run $a[l..r)$ sums to $P_r - P_l$, which is $0$
mod $n$. Scanning the prefix sums and remembering the first position of
each remainder finds it in one pass:</p>
<img src="img/pigeonhole.svg" alt="left: the 7 prefix sums of 4 9 1 7 5 3, taken mod 6, dropped into 6 boxes; P3 = 14 and P5 = 26 share box 2, so a[3..5) = 7 + 5 = 12 is a multiple of 6. Right: the probability that k people share a birthday, rising past one half at k = 23" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The same counting shows that iterating any function $f$ on a set of
$n$ values from a start $x$ must repeat within $n$ steps. The values
$x, f(x), f(f(x)), \ldots$ are $n + 1$ draws from $n$ possibilities, and
once one value repeats, the walk cycles forever. That is the rho shape:
a tail into a loop.</p>
<p>It also says why no lossless compressor can shorten
every file. There are $2^m$ files of $m$ bits but only $2^m - 1$ shorter
ones, so two would have to share a compressed form. Every compressor,
<a href="../huffman-coding/index.html">Huffman Coding</a> included,
makes some inputs longer.</p>

<h3 id="the-birthday-paradox">The Birthday Paradox</h3>
<p>If $k$ items land in $n$ boxes at random, all are in different boxes
with probability
$$\left(1 - \tfrac{1}{n}\right)\left(1 - \tfrac{2}{n}\right)\cdots\left(1 - \tfrac{k-1}{n}\right) \approx e^{-k(k-1)/2n},$$
because the $i$-th item must miss the $i - 1$ boxes already used.</p>
<p>The
approximation is $1 - x \approx e^{-x}$ for each factor, which turns the
product into $e^{-(1 + 2 + \dots + (k - 1))/n}$, and $1 + 2 + \dots + (k - 1) =
k(k-1)/2$. Setting that equal to $\frac12$ gives $k^2 \approx 2 n \ln 2$, so a
collision becomes more likely than not once $k \approx \sqrt{2 \ln 2}\,\sqrt n
\approx 1.18\sqrt{n}$: $23$ people for $365$ days. The first collision is expected after about
$\sqrt{\pi n / 2}$ items, $24.6$ for birthdays. Pairs are what matter: $k$
items make $k(k-1)/2$ pairs, and each pair collides with probability
$1/n$.</p>
<p>This is why a hash of $b$ bits gives only about $b/2$ bits of
collision resistance. Finding two inputs with the same
<a href="../sha-256/index.html">SHA-256</a> hash takes about $2^{128}$
tries, not $2^{256}$. It is why random $64$-bit identifiers are safe for
billions of items but $32$-bit ones are not. Pollard's rho finds a factor
$p$ in about $\sqrt{p}$ steps, because the walk modulo $p$ is expected
to repeat that soon. Floyd's tortoise and hare then finds the repeat
without storing the walk.</p>

<h3 id="finding-a-collision">Finding a Collision</h3>
<p>To find a collision of a hash truncated to $b$ bits, hash $0, 1, 2,
\ldots$ and keep a table from hash to input until an output repeats.
After about $\sqrt{\pi 2^b / 2}$ inputs, $82{,}000$ for $32$ bits, it
does.</p>
<p>The table costs memory proportional to the number of inputs. The
rho method needs almost none: iterate $x \mapsto h(x)$ and detect the
cycle, whose entry point is two different inputs with the same hash. The
demo uses the table, which is simpler, and reports how many draws each
search took.</p>
<p>The demo's code found a run with sum divisible by $n$ in $2{,}000$
random arrays. Iterating $500$ random functions always repeated within
$n$ steps. $40$ collision searches on a $32$-bit hash took $70{,}079$
draws on average, against the predicted $82{,}137$. For $8$ to $20$ bits,
$200$ searches each averaged within $15\%$ of $\sqrt{\pi 2^b / 2}$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>divisible_run(a) {                   # a non-empty run with sum = 0 mod n
  first <- {0: 0}; p <- 0
  for i in 0..n-1 {
    p <- (p + a[i]) mod n
    if p in first: return [first[p], i + 1)
    first[p] <- i + 1
  }                                  # never reached: n + 1 sums, n remainders
}
find_collision(h) {                  # about sqrt(pi N / 2) calls for N outputs
  seen <- {}
  for x in 0, 1, 2, ... {
    if h(x) in seen: return (seen[h(x)], x)
    seen[h(x)] <- x
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can find a run whose sum is divisible by the array's length,
work out the birthday odds for any number of days, and search for
collisions of a hash cut down to a few bits.</p>
'''
demo_js = ESC + r'''

function phRun() {
    const a = document.getElementById('pha').value.split(/[\s,]+/).filter(Boolean).map(Number), out = document.getElementById('phout');
    if (!a.length || a.some(v => !Number.isInteger(v))) { out.textContent = 'Whole numbers only.'; return; }
    const n = a.length, [l, r] = divisibleRun(a), P = [0]; a.forEach(x => P.push(P[P.length - 1] + x));
    out.textContent = n + ' numbers, so ' + (n + 1) + ' prefix sums and ' + n + ' remainders mod ' + n + ': P' + l + ' = ' + P[l] + ' and P' + r + ' = ' + P[r] + ' both leave ' + (((P[l] % n) + n) % n) +
        ', so a[' + l + '..' + r + ') = ' + a.slice(l, r).join(' + ') + ' = ' + (P[r] - P[l]) + ', a multiple of ' + n + '.';
}
function phBirthday() {
    const n = Math.floor(+document.getElementById('phn').value), k = Math.floor(+document.getElementById('phk').value), out = document.getElementById('phbout');
    if (!(n >= 1) || !(k >= 1) || n > 1e7) { out.textContent = 'Use whole numbers, at most 10,000,000 boxes.'; return; }
    out.textContent = 'With ' + n.toLocaleString('en-US') + ' equally likely values, ' + k + ' draws repeat one with probability ' + collisionProbability(k, n).toFixed(4) + '. A repeat becomes more likely than not at ' + birthdayThreshold(n) +
        ' draws, and the first repeat is expected at draw ' + expectedFirstCollision(n).toFixed(2) + ' (√(πn/2) = ' + Math.sqrt(Math.PI * n / 2).toFixed(2) + ').';
}
let phSeed = 0;
function phCollide() {
    const b = Math.floor(+document.getElementById('phbits').value), out = document.getElementById('phcout');
    if (!(b >= 1 && b <= 28)) { out.textContent = 'Use 1 to 28 bits.'; return; }
    const runs = [];
    for (let t = 0; t < 20; t++) runs.push(findCollision(b, phSeed++));
    const c = runs[0], mean = runs.reduce((s, r) => s + r.draws, 0) / runs.length, mask = (2 ** b - 1);
    out.textContent = 'Inputs ' + c.a + ' and ' + c.b + ' share the ' + b + '-bit hash ' + c.hash.toString(16).padStart(Math.ceil(b / 4), '0') + ' (' + c.draws + ' draws). Over 20 searches: ' + Math.round(mean).toLocaleString('en-US') + ' draws on average, against √(π 2^' + b + ' / 2) = ' +
        Math.round(Math.sqrt(Math.PI * (mask + 1) / 2)).toLocaleString('en-US') + ' predicted and ' + (mask + 2).toLocaleString('en-US') + ' that pigeonhole guarantees.';
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input id="pha" size="30" value="4 9 1 7 5 3"/></label>
  <button onClick="phRun()">Find a run divisible by n</button>
  <p id="phout"></p>
  <label>values (days) <input id="phn" size="8" value="365"/></label>
  <label>draws (people) <input id="phk" size="4" value="23"/></label>
  <button onClick="phBirthday()">Birthday odds</button>
  <p id="phbout"></p>
  <label>hash bits <input id="phbits" size="3" value="24"/></label>
  <button onClick="phCollide()">Find collisions</button>
  <p id="phcout"></p>
</div>'''
further = [
 '<li>Über Aufteilungs- und Besetzungswahrscheinlichkeiten - von Mises (1939), Revue de la Faculté des Sciences de l\'Université d\'Istanbul 4, pages 145-163, the birthday problem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933667">A Monte Carlo Method for Factorization</a> - Pollard (1975), the rho method and its square-root running time.</li>',
 '<li>Proofs from THE BOOK - Aigner and Ziegler (sixth edition 2018), chapter "Pigeon-hole and double counting".</li>',
]
page('pigeonhole/index.html', 'Pigeonhole Principle and the Birthday Paradox', body, 'cores/pigeonhole.js', demo_js, demo_html, 'phRun(); phBirthday(); phCollide();', further)
