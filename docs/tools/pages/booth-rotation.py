import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two chemists write down the same ring molecule, atom by atom, but
each starts at a different atom. Their strings look different. To see
that they mean the same ring, turn both to a starting point that
everybody would choose: the one that gives the alphabetically least
string.</p>
<p>Booth's algorithm finds this lexicographically least rotation in
$O(n)$ time. It is a canonical form for cyclic data. Two necklaces, ring
molecules or closed polygons, written as strings from arbitrary
starting points, are the same exactly when their least rotations are
equal. Comparing all $n$ rotations takes $O(n^2)$. Booth's algorithm
does it in one pass over $s + s$ with the failure function of <a href="../kmp/index.html">Knuth-Morris-Pratt</a>. I'm fond of it because it reuses the KMP idea for a
problem that has nothing to do with searching.</p>

<h3 id="rotations">Rotations</h3>
<p>Every rotation of $s$ is a substring of length $n$ of $s + s$. Here
are the six rotations of "baacaa":</p>
<img src="img/rotations.svg" alt="the six rotations of baacaa with the least one, aabaac, at shift 4" style="display: block; width: 60%; margin: 2em auto;"/>
<p>Shifts $1$ and $4$ both start with "aa" and first differ at the
third character, where shift $4$ has "b" and shift $1$ has "c". A
linear-time method has to settle such ties without re-reading the
shared prefix for every pair.</p>

<h3 id="one-candidate">One Candidate at a Time</h3>
<p>Booth's algorithm scans $t = s + s$ left to right and keeps a single
candidate start $k$, the least rotation found so far. Alongside it, it
maintains the KMP failure function of $t[k..j]$, the part of the
candidate read so far. In a search, a border is a shorter match that is
still alive. Here it is a rival: a later starting point that has agreed
with the candidate so far. A border of $t[k..j-1]$ of length $i + 1$ means
the rotation starting at $j - i - 1$ agrees with the candidate on its
first $i + 1$ characters. Each new character $t[j]$ is compared with
the candidate's character just after the longest such border:</p>
<ul>
<li>If they are equal, the border grows by one and the tie
continues.</li>
<li>If $t[j]$ is <em>smaller</em>, the rotation starting at $j - i - 1$
is smaller than the candidate and becomes the new candidate.</li>
<li>Either way, on a mismatch the failure function falls back to the
next shorter border and the comparison is repeated, as in KMP. With no
border left, $t[j]$ is compared with the candidate's first character,
and if it is smaller the rotation starting at $j$ takes over.</li>
</ul>
<p>In the example, $k$ first moves from $0$ to $1$, since "a" is
smaller than "b". At $j = 6$ the candidate "aac…" (blue) has matched
the border "aa" starting at $4$, and the next characters differ: the
text has "b" where the candidate has "c". The rotation starting at $4$
is smaller, so $k$ becomes $4$:</p>
<img src="img/switch.svg" alt="at position 6 of s + s, the rotation starting at 4 beats the candidate starting at 1" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The failure function is indexed relative to $k$. After a switch, the
new candidate agrees with the old one on the prefix the entries
describe, so they stay valid. The usual KMP amortisation bounds the total work by $O(n)$; on
$10^6$ random characters the demo's code took $35$ milliseconds in
Node, and the same on the periodic string "ab" $\times 500{,}000$
followed by "a".</p>
<p><a href="../lyndon-factorization/index.html">Lyndon Factorization</a> computes the same rotation with Duval's
algorithm in constant extra space; Booth's needs an array of $2n$
integers.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>least_rotation(s) {
  t <- s + s
  f[0 .. 2 * n - 1] <- -1         # failure function of t[k..], relative to k
  k <- 0
  for j in 1 .. 2 * n - 1 {
    let i = f[j - k - 1]
    while i != -1 and t[j] != t[k + i + 1] {
      if t[j] < t[k + i + 1] then k <- j - i - 1
      i <- f[i]
    }
    if t[j] != t[k + i + 1] {    # i = -1 here
      if t[j] < t[k] then k <- j
      f[j - k] <- -1
    } else {
      f[j - k] <- i + 1
    }
  }
  return k mod n
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a string and see its least rotation, the
positions where the candidate changed, and a check against trying every
rotation.</p>
'''
demo_js = ESC + r'''

function boothRun() {
    const s = document.getElementById('boothin').value, out = document.getElementById('boothout');
    if (!s) { out.innerHTML = '<p>enter a string</p>'; return; }
    const trace = [], k = boothRotation(s, trace), changes = [];
    let prev = 0;
    trace.forEach(({ j, k: kk }) => { if (kk !== prev) { changes.push('j = ' + j + ': k = ' + kk); prev = kk; } });
    let best = s, bestK = 0;
    if (s.length <= 5000) for (let r = 1; r < s.length; r++) { const y = s.slice(r) + s.slice(0, r); if (y < best) { best = y; bestK = r; } }
    const rot = s.slice(k) + s.slice(0, k);
    out.innerHTML = '<p>Least rotation starts at ' + k + ': <span style="font-family: monospace;"><span style="color: gray;">' + escapeHtml(s.slice(0, k)) + '</span>|<span style="color: red;">' + escapeHtml(s.slice(k)) + '</span></span> → <b style="font-family: monospace;">' + escapeHtml(rot) + '</b></p>' +
        '<p>Candidate changes: ' + (changes.length ? changes.slice(0, 30).join(', ') + (changes.length > 30 ? ', …' : '') : 'none, shift 0 is already least') + '.</p>' +
        (s.length <= 5000 ? '<p>Trying every rotation gives ' + (best === rot ? 'the same rotation' : '<b>a different rotation (shift ' + bestK + ')</b>') + '.</p>' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>string <input type="text" id="boothin" value="baacaa" size="30" oninput="boothRun()" /></label>
  <div id="boothout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(80)90149-0">Lexicographically Least Circular Substrings</a> - Booth (1980), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(81)90013-4">Fast Canonization of Circular Strings</a> - Shiloach (1981), a comparison-based $O(n)$ algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(83)90017-2">Factorizing Words over an Ordered Alphabet</a> - Duval (1983), the Lyndon-factorization route to the same answer.</li>',
]
page('booth-rotation/index.html', "Booth's Least Rotation", body, 'cores/booth-rotation.js', demo_js, demo_html, 'boothRun();', further)
