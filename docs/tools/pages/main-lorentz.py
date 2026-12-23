import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In "banana", "an" is followed at once by another "an", and "na" by
another "na". How do you find all such echoes in a long text, without
trying every piece of it?</p>
<p>The Main-Lorentz algorithm finds all the
<em>squares</em> of a string, substrings of the form $uu$ like
<code>abab</code> or <code>aa</code>, also called tandem repeats.
Checking every start and length is $O(n^3)$ with direct comparison, or
$O(n^2)$ with a little care. Main and Lorentz showed in 1984 that divide
and conquer with <a href="../z-algorithm/index.html">Z-Algorithm</a>
finds them all in $O(n \log n)$ time, reporting squares in groups so that
the output, which can itself be quadratic for strings like
<code>aaaa…</code>, does not dominate. Tandem repeats matter in DNA, where
repeated segments are markers for genetic fingerprinting and for disease,
in compression, and in combinatorics on words, where a square-free word
over three letters exists in any length (Thue, 1906). I like it because
splitting a string in half leaves only one kind of square to find
cleverly: the kind that straddles the cut.</p>

<h3 id="squares-across-the-middle">Squares Across the Middle</h3>
<p>Split $s$ into a left half $u$ and a right half $v$. Every square lies
inside $u$, inside $v$, or crosses the boundary; the first two kinds are
found by recursion, so the work is in the third. Take a crossing square
whose first copy of the repeated half ends at or before the boundary, a
"left" square (the right ones are symmetric).</p>
<p>The first letter of $v$ then belongs to the second copy, and the same
letter stands in the first copy, one half-length earlier. Fix that earlier
position, at distance $l$ before the boundary, and the half has length
exactly $l$. Now compare the text around the two places. Going left, the
letters before the earlier position must agree with the letters before the
boundary. Going right, the letters from the earlier position on must agree
with $v$. The longest such matches, $k_1$ and
$k_2$, come straight from Z-functions of $u$ reversed and of $v$ joined
with $u$: if $k_1 + k_2 \ge l$, every split $l_1$ of the half with
$l - k_2 \le l_1 \le k_1$ gives a square.</p>
<p>Cut abcabcab into abca and bcab. The right half begins with b, and the
b before it stands $l = 3$ letters earlier. To the left of both places
stands an a, and then the text begins, so $k_1 = 1$. To the right, all
three letters agree. So there are two squares, abcabc and bcabca.</p>
<img src="img/split.svg" alt="the string abcababcabab split into halves u and v; four squares cross the boundary and are drawn as red pairs of equal bars, one square lies entirely inside v and is drawn in grey" style="display: block; width: 75%; margin: 2em auto;"/>
<p>Each level of the recursion computes four Z-functions over strings of
total length $O(n)$, then one constant-time check per position, so the
level is $O(n)$ apart from the output, and there are $\log_2 n$ levels.
The squares found for one position form a contiguous range of offsets,
so they can be reported as $O(n \log n)$ groups even when there are
$\Theta(n^2)$ individual squares, as in <code>aaaa…</code>. The tests
compare every square against brute force on $2000$ random strings, and
check a $200$-letter square-free ternary word derived from the
Thue-Morse sequence.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>squares(s) {
  if |s| < 2: return
  u, v <- the two halves of s; squares(u); squares(v)
  z1 <- Z(reverse u); z2 <- Z(v # u); z3 <- Z(reverse u # reverse v); z4 <- Z(v)
  for each position c {                  # the twin of the letter at the boundary
    l <- its distance from the boundary (the half-length)
    k1, k2 <- the two matches around it, from the Z-arrays
    if k1 + k2 >= l: report the squares for every split l1 in [l - k2, k1]
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a string to list its squares, drawn as pairs of equal bars under
it. Try a run of one letter, the Fibonacci word or Thue-Morse.</p>
'''
demo_js = ESC + r'''

function mlRun() {
    const s = document.getElementById('mls').value.slice(0, 40), out = document.getElementById('mlfig');
    const sq = squares(s), n = s.length, C = Math.min(26, Math.floor(440 / Math.max(1, n)));
    const shown = sq.slice(0, 40), H = 46 + shown.length * 12;
    let svg = '<svg viewBox="0 0 480 ' + H + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the squares of the string">';
    s.split('').forEach((ch, k) => svg += '<rect x="' + (20 + k * C) + '" y="6" width="' + C + '" height="24" fill="none" stroke="#999999"/><text x="' + (20 + k * C + C / 2) + '" y="23" text-anchor="middle" font-size="' + Math.min(14, C) + '">' + escapeHtml(ch) + '</text>');
    const COL = ['blue', 'red', 'green', 'darkorange', 'purple', 'teal'];
    shown.forEach(([i, l], k) => { const y = 38 + k * 12, c = COL[l % 6]; svg += '<rect x="' + (21 + i * C) + '" y="' + y + '" width="' + (l * C - 2) + '" height="8" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '"/><rect x="' + (21 + (i + l) * C) + '" y="' + y + '" width="' + (l * C - 2) + '" height="8" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '"/>'; });
    out.innerHTML = svg + '</svg>';
    const naive = squaresNaive(s).length;
    document.getElementById('mlnote').textContent = sq.length + ' square' + (sq.length === 1 ? '' : 's') + (sq.length > 40 ? ' (the first 40 drawn)' : '') + '; brute force finds ' + naive + '.' + (sq.length ? ' The longest is "' + s.slice(sq.reduce((b, x) => x[1] > b[1] ? x : b)[0], sq.reduce((b, x) => x[1] > b[1] ? x : b)[0] + 2 * sq.reduce((b, x) => x[1] > b[1] ? x : b)[1]) + '".' : ' The string is square-free.');
}
function mlSet(kind) {
    let w = '';
    if (kind === 'run') w = 'aaaaaaaaaaaa';
    if (kind === 'fib') { let a = 'b', b = 'a'; while (b.length < 34) [a, b] = [b, b + a]; w = b.slice(0, 34); }
    if (kind === 'tm') { let t = '0'; while (t.length < 32) t += t.split('').map(c => c === '0' ? '1' : '0').join(''); w = t; }
    if (kind === 'sf') { let t = '0'; while (t.length < 40) t += t.split('').map(c => c === '0' ? '1' : '0').join(''); for (let i = 0; i + 1 < t.length && w.length < 36; i++) w += t[i] === t[i + 1] ? 'a' : t[i] === '0' ? 'b' : 'c'; }
    document.getElementById('mls').value = w; mlRun();
}
'''
demo_html = r'''
<div id="demo">
  <p><label>string <input id="mls" value="abcababcabab" maxlength="40" size="34" oninput="mlRun()" /></label></p>
  <p><button onClick="mlSet('run')">a run of a</button> <button onClick="mlSet('fib')">Fibonacci word</button> <button onClick="mlSet('tm')">Thue-Morse</button> <button onClick="mlSet('sf')">square-free</button></p>
  <div id="mlfig"></div>
  <p id="mlnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(84)90021-X">An O(n log n) Algorithm for Finding All Repetitions in a String</a> - Main and Lorentz (1984).</li>',
]
page('main-lorentz/index.html', 'Main-Lorentz: Finding All Squares', body, 'cores/main-lorentz.js', demo_js, demo_html, 'mlRun();', further)
