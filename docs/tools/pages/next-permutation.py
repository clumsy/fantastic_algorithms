import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Somebody is writing down every arrangement of five numbers in
dictionary order and has just written $1, 3, 5, 4, 2$. What comes next?
You don't need the rest of the list to answer, only the line in front of
you.</p>
<p>The next-permutation algorithm rearranges a sequence, in place, into
the next one in lexicographic order. Called
repeatedly from the sorted order, it visits every arrangement exactly
once, and when values repeat it skips duplicates automatically, so
"mississippi" yields its $34{,}650$ distinct arrangements, not $11!$.
It is C++'s <code>std::next_permutation</code> and goes back to
Narayana Pandita in the fourteenth century. I'm fond of it because it
needs no memory beyond the sequence itself and only a few swaps on
average.</p>

<h3 id="three-steps">Three Steps</h3>
<p>Think of the mileage counter in a car. When its last digits are all
nines, they can't go any higher, so the digit before them goes up by one
and they start again from zero. In a permutation, a falling tail plays
the part of the nines.</p>
<p>The next permutation changes as little as possible at the end. A
suffix that is non-increasing, like $5, 4, 2$ in $1, 3, 5, 4, 2$, is
already the last arrangement of its values, so the change must happen
just before it, at the <em>pivot</em> $3$:</p>
<img src="img/steps.svg" alt="1 3 5 4 2 becomes 1 4 2 3 5 in three steps" style="display: block; width: 85%; margin: 2em auto;"/>
<ul>
<li>Find the pivot: the last position $i$ with $a_i < a_{i+1}$. If
there is none, the sequence is the last permutation.</li>
<li>Swap it with the smallest value in the suffix that is larger than
it, which is the rightmost one larger than it, since the suffix is
decreasing.</li>
<li>Reverse the suffix. It is still non-increasing after the swap, and
reversing makes it the smallest arrangement of its values.</li>
</ul>
<p>The result is $1, 4, 2, 3, 5$. Using strict comparisons for the
pivot ($a_i < a_{i+1}$) and for the swap partner is what skips repeated
arrangements of equal values. The suffix is short most of the time: the
work averages to a constant per call, though a single call can take
$O(n)$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>next_permutation(a) {
  let i = the largest index with a[i] < a[i + 1]
  if there is none { reverse(a); return false }     # wrapped back to the first
  let j = the largest index with a[j] > a[i]
  swap a[i], a[j]
  reverse a[i + 1 ..]
  return true
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can step through the arrangements of any word or list, or
list them all.</p>
'''
demo_js = ESC + r'''

let npA = null;
function npStart() { npA = document.getElementById('npin').value.split(document.getElementById('npin').value.includes(' ') ? /\s+/ : '').filter(s => s !== ''); npA.sort(); npShow('first (sorted)'); }
function npStep() { if (!npA) npStart(); const more = nextPermutation(npA); npShow(more ? 'next' : 'that was the last; wrapped to the first'); }
function npShow(msg) { document.getElementById('npout').innerHTML = '<p>' + msg + ': <b style="font-family: monospace;">' + escapeHtml(npA.join(' ')) + '</b></p>'; }
function npAll() {
    const items = document.getElementById('npin').value.split(document.getElementById('npin').value.includes(' ') ? /\s+/ : '').filter(s => s !== '');
    let count = 0; const first = [];
    for (const p of permutations(items)) { if (count < 60) first.push(p.join(items.some(s => s.length > 1) ? ' ' : '')); count++; if (count > 5e6) break; }
    let fact = 1; for (let i = 2; i <= items.length; i++) fact *= i;
    document.getElementById('npout').innerHTML = '<p>' + count.toLocaleString() + ' distinct arrangements (' + items.length + '! = ' + fact.toLocaleString() + ' counting repeats):</p><p style="font-family: monospace; word-break: break-all;">' + first.map(escapeHtml).join(' ') + (count > 60 ? ' …' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>items <input type="text" id="npin" value="aabc" size="20" onchange="npStart()" /></label>
  <button onClick="npStart()">First</button>
  <button onClick="npStep()">Next</button>
  <button onClick="npAll()">List all</button>
  <div id="npout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/356689.356692">Permutation Generation Methods</a> - Sedgewick (1977), a survey of this and other orders.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Permutation#Generation_in_lexicographic_order">Generation in lexicographic order</a> - Wikipedia, on the algorithm and Narayana Pandita.</li>',
 '<li><a href="../permutation-rank/index.html">Ranking Permutations</a> - jumping straight to the k-th permutation in the same order.</li>',
]
page('next-permutation/index.html', 'Next Permutation', body, 'cores/next-permutation.js', demo_js, demo_html, 'npStart();', further)
