import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Was this paragraph copied from somewhere? Comparing it letter by
letter with every place it could have come from is slow. Comparing two
numbers is quick. So turn each stretch of text into a number, and
compare those.</p>
<p>The Rabin-Karp algorithm finds a pattern
in a text by comparing <em>hashes</em> of text windows with the hash of
the pattern. A rolling hash moves from one window to the next in
constant time, so the search is linear on average, and characters are
compared only where the hashes agree. Its real strength is beyond
single-pattern search: the same rolling hash finds repeated substrings,
compares many windows at once, and underlies plagiarism detection and
<code>rsync</code>-style chunking. I'm fond of it because it turns
string comparison into arithmetic.</p>

<h3 id="a-rolling-hash">A Rolling Hash</h3>
<p>Read a window of $m$ characters as a number in base $b$, modulo a
prime $q$:
$$ h(s_i \ldots s_{i+m-1}) = \left(s_i b^{m-1} + s_{i+1} b^{m-2} + \cdots + s_{i+m-1}\right) \bmod q. $$
Sliding the window by one drops the leading character and appends a
new one:
$$ h_{i+1} = \left( (h_i - s_i b^{m-1})\, b + s_{i+m} \right) \bmod q, $$
one subtraction, one multiplication and one addition, whatever the
window length. Here is the textbook example with decimal digits,
$b = 10$ and $q = 13$, searching for $31415$, whose hash is $7$:</p>
<img src="img/windows.svg" alt="the hash of every 5-digit window modulo 13; two windows hash to 7" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Two windows hash to $7$. At position $6$ the digits really are
31415 (blue). At position $12$ they are 67399, which is also $7$ modulo
$13$ (red): a <em>spurious hit</em>, caught by comparing the
characters.</p>
<p>Now slide the window from $31415$ to $14152$. The $3$ in front is
worth $3 \cdot 10^4$, and $10^4$ is $3$ modulo $13$, so take away $9$:
$7 - 9 = -2$. Shift by one digit: $-20$. Add the new $2$: $-18$, which
is $8$ modulo $13$. And indeed $14152 = 13 \cdot 1088 + 8$. The three
digits in the middle were never looked at.</p>

<h3 id="choosing-the-base">Choosing the Base</h3>
<p>With a large prime $q$ and a base $b$ chosen <em>at random</em>,
two different strings of length $m$ collide with probability at most
about $m / q$: their difference is a polynomial in $b$ of degree below
$m$, which has fewer than $m$ roots modulo $q$. With $q = 2^{31} - 1$
that is negligible, and an adversary who does not know $b$ cannot
construct collisions. A fixed, bad base shows what can go wrong: with
$b = 1$ the hash is just the sum of the characters, and in $20{,}000$
random characters the demo's code met $1{,}875$ spurious hits; with a
random base it met none in $10^6$.</p>
<p>The demo's code keeps every product below $2^{53}$, the largest
integer a JavaScript double holds exactly, by splitting the multiplier
into $16$-bit halves.</p>

<h3 id="beyond-one-pattern">Beyond One Pattern</h3>
<p>Because a window's hash does not depend on the pattern, all windows
of the text can be hashed once and put in a set. That finds a
substring of length $L$ that occurs twice in linear expected time, and
with a binary search on $L$ gives the longest repeated substring in
$O(n \log n)$. Comparing hashes of all $k$ patterns of one length
against each window searches for many patterns of that length at
once.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>rabin_karp(text, pat) {
  pick a random base b; q is a large prime
  hp <- hash(pat); ht <- hash(text[0 .. m)); top <- b^(m-1) mod q
  for s in 0 .. n-m {
    if ht = hp and text[s .. s+m) = pat then report s
    ht <- ((ht - text[s] * top) * b + text[s + m]) mod q
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can search a pattern in a text and see how many windows
had a matching hash. Base $1$ shows what a weak hash does.</p>
'''
demo_js = ESC + r'''

function rkRun() {
    const text = document.getElementById('rktext').value, pat = document.getElementById('rkpat').value;
    const weak = document.getElementById('rkweak').checked, st = { checks: 0, collisions: 0 };
    const hits = rabinKarp(text, pat, weak ? 1 : undefined, st);
    const cover = new Uint8Array(text.length); hits.forEach(h => cover.fill(1, h, h + pat.length));
    const marked = text.length <= 3000 ? Array.from(text).map((c, i) => cover[i] ? '<span style="color: red; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('') : '(long text)';
    let rep = '';
    for (let L = Math.min(40, text.length); L >= 2; L--) { const p = repeatedSubstring(text, L); if (p >= 0) { rep = '"' + escapeHtml(text.substr(p, L)) + '" (length ' + L + ')'; break; } }
    document.getElementById('rkout').innerHTML = '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p><p>' + hits.length + ' matches' + (hits.length ? ' at ' + hits.slice(0, 20).join(', ') : '') +
        '. Windows whose hash matched: ' + st.checks + ', of which spurious: ' + st.collisions + '.' + (rep ? ' Longest repeated substring up to 40 characters: ' + rep + '.' : '') + '</p>';
}
function rkRandom() {
    document.getElementById('rktext').value = Array.from({ length: 2000 }, () => 'abcd'[Math.floor(Math.random() * 4)]).join('');
    document.getElementById('rkpat').value = 'abcda';
    rkRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>pattern <input type="text" id="rkpat" value="31415" size="12" oninput="rkRun()" /></label>
  <label><input type="checkbox" id="rkweak" onchange="rkRun()" /> base 1 (a weak hash)</label>
  <button onClick="rkRandom()">Random text</button><br/>
  <textarea id="rktext" rows="3" cols="60" oninput="rkRun()">2359023141526739921</textarea>
  <div id="rkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1147/rd.312.0249">Efficient Randomized Pattern-Matching Algorithms</a> - Karp and Rabin (1987), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rabin%E2%80%93Karp_algorithm">Rabin-Karp algorithm</a> - Wikipedia, including multiple-pattern search.</li>',
]
page('rabin-karp/index.html', 'Rabin-Karp', body, 'cores/rabin-karp.js', demo_js, demo_html, 'rkRun();', further)
