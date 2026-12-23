import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Imagine a book that lists every order of a deck of $52$ cards, sorted
like a dictionary. It could never be printed: the number of its lines has
$68$ digits. Yet you can work out which line your own shuffled deck is
on, and what stands on any line you name.</p>
<p>This post describes how to do both for the permutations of $n$ items:
turning a permutation into its position in lexicographic order
(<em>ranking</em>) and back (<em>unranking</em>). With the factorial
number system both directions take $n$ steps, and a Fenwick tree makes
each step $O(\log n)$. A rank is a compact key for a permutation in a
hash table or a search over puzzle states, and unranking a random number
gives a uniformly random permutation. I'm fond of it because $n!$
orderings get a number system of their own.</p>

<h3 id="the-factorial-number-system">The Factorial Number System</h3>
<p>In lexicographic order, the permutations of $\{0, 1, 2, 3\}$ come in
four blocks of $3! = 6$, by first element. A permutation starting with
$2$ comes after the blocks starting with $0$ and $1$: two blocks, $12$
permutations. Within its block, the second element decides among
$2!$-sized blocks of the values left, and so on:</p>
<img src="img/rank.svg" alt="ranking 2 0 3 1: 2 times 3 factorial plus 0 plus 1 plus 0 gives 13" style="display: block; width: 85%; margin: 2em auto;"/>
<p>So the rank is $\sum_i c_i \,(n - 1 - i)!$, where $c_i$ counts the
values smaller than $p_i$ not used before position $i$. The digits
$c_i$ satisfy $0 \leq c_i \leq n - 1 - i$: they are the rank written in
the <em>factorial number system</em>, whose place values are $3!, 2!,
1!, 0!$. Hours, minutes and seconds are such a system too: each place has
its own worth and its own largest digit.</p>
<p>Unranking divides by those place values to recover the digits,
and then picks the $c_i$-th smallest value still unused, counting from
$0$. For rank $13$, $13 = 2 \cdot 6 + 1$, so the first value is $2$. Next,
$1 = 0 \cdot 2 + 1$ gives the smallest unused value, $0$. Then
$1 = 1 \cdot 1$ skips the $1$ and picks $3$, and $1$ is left for the
end: $2, 0, 3, 1$.</p>
<p>Counting smaller unused values naively is $O(n)$ per position, so
$O(n^2)$ in all; a Fenwick tree over the unused values gives the count,
and its descent gives the $k$-th unused value, in $O(\log n)$ each.
Ranks of long permutations exceed $2^{53}$ quickly, so the demo's code
uses BigInt: the orderings of a $52$-card deck are numbered by $68$-digit
ranks. Myrvold and Ruskey give a linear-time ranking for a different,
non-lexicographic order.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>rank(p) {
  r <- 0; mark all values unused
  for i in 0 .. n-1 {
    r <- r + (number of unused values below p[i]) * (n - 1 - i)!
    mark p[i] used
  }
  return r
}

unrank(n, r) {
  for i in 0 .. n-1 {
    let c = r div (n - 1 - i)!; r <- r mod (n - 1 - i)!
    p[i] <- the c-th smallest unused value; mark it used
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can rank a permutation of $0$ to $n - 1$, unrank a number,
or shuffle a deck by unranking a random rank.</p>
'''
demo_js = ESC + r'''

function rpRank() {
    const p = document.getElementById('rpp').value.split(/[\s,]+/).filter(Boolean).map(Number), n = p.length, out = document.getElementById('rpout');
    if (!n || [...p].sort((a, b) => a - b).some((v, i) => v !== i)) { out.innerHTML = '<p>enter a permutation of 0 to n - 1</p>'; return; }
    const r = rankPermutation(p), f = factorials(n);
    out.innerHTML = '<p>Rank <b>' + r + '</b> of ' + f[n] + ' permutations (' + n + '!). Unranking it gives back ' + unrankPermutation(n, r).join(' ') + '.</p>';
}
function rpUnrank() {
    const n = Math.max(1, Math.min(200, parseInt(document.getElementById('rpn').value, 10) || 8)), f = factorials(n), out = document.getElementById('rpout');
    let r; try { r = BigInt(document.getElementById('rpr').value.trim() || '0'); } catch (e) { out.innerHTML = '<p>the rank must be an integer</p>'; return; }
    if (r < 0n || r >= f[n]) { out.innerHTML = '<p>the rank must be between 0 and ' + n + '! − 1 = ' + (f[n] - 1n) + '</p>'; return; }
    const p = unrankPermutation(n, r); document.getElementById('rpp').value = p.join(' ');
    out.innerHTML = '<p>Permutation number ' + r + ' of ' + n + ' items: <b>' + p.join(' ') + '</b>.</p>';
}
function rpDeck() {
    const f = factorials(52); let r = 0n; for (let i = 0; i < 8; i++) r = (r << 32n) | BigInt(Math.floor(Math.random() * 4294967296));
    r %= f[52];                                       // 256 random bits, reduced: a negligible bias for a demo
    const suits = '♠♥♦♣', ranks = 'A23456789TJQK', p = unrankPermutation(52, r);
    document.getElementById('rpout').innerHTML = '<p>Deck number ' + r + ':</p><p style="font-family: monospace; word-break: break-all;">' + p.map(c => ranks[c % 13] + suits[Math.floor(c / 13)]).join(' ') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>permutation <input type="text" id="rpp" value="2 0 3 1" size="24" oninput="rpRank()" /></label><br/>
  <label>n <input type="number" id="rpn" value="8" min="1" max="200" style="width: 4em;" /></label>
  <label>rank <input type="text" id="rpr" value="10000" size="24" /></label>
  <button onClick="rpUnrank()">Unrank</button>
  <button onClick="rpDeck()">Random deck</button>
  <div id="rpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Factorial_number_system">Factorial number system</a> - Wikipedia, also called factoradic.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0020-0190(01)00141-7">Ranking and Unranking Permutations in Linear Time</a> - Myrvold and Ruskey (2001).</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - the counting structure used here.</li>',
]
page('permutation-rank/index.html', 'Ranking Permutations', body, 'cores/permutation-rank.js', demo_js, demo_html, 'rpRank();', further)
