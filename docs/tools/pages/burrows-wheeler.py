import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Shuffle the letters of a book, and the book is lost. But there is one
way of shuffling that puts equal letters next to each other in long runs,
and that you can undo with nothing but the shuffled letters in your
hand.</p>
<p>This is the Burrows-Wheeler transform. It compresses
nothing by itself; it makes the text easy for simple coders to
compress. bzip2 is the transform followed by run-length and move-to-front
steps and Huffman coding, and the same transform, kept in compressed form, is the
FM-index with which DNA aligners search whole genomes. Burrows and
Wheeler published it in 1994. I'm fond of it because a permutation of
the text that looks scrambled remembers enough to put itself back
together.</p>

<h3 id="sorted-rotations">Sorted Rotations</h3>
<p>Add a sentinel $\$$, smaller than every other character, and write
down all rotations of the text. Sort them, and keep the last column $L$.
That column is the transform. In a long English text, the rotations
starting with "he " are sorted together, and the characters just
before them, in column $L$, are mostly "t", so $L$ has long runs:</p>
<img src="img/rotations.svg" alt="the seven sorted rotations of banana$, with the first column F and the last column L = annb$aa, and arrows linking the three a's of L to the three a's of F in the same order" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Sorting the rotations is sorting the suffixes of the text with the
sentinel, so a suffix array gives the transform in $O(n \log n)$ or
even $O(n)$ time without building the $n$ rotations. The demo's code
uses prefix doubling on cyclic shifts.</p>

<h3 id="undoing-it">Undoing It</h3>
<p>The first column $F$ holds the same characters as $L$, sorted, so it
can be rebuilt from $L$. In every row, $L$'s character comes just before
$F$'s in the text. And the occurrences of each character appear in the
same order in $L$ as in $F$: the $k$-th "a" of $L$ and the $k$-th "a" of
$F$ are the same "a" of the text, because rotations that begin with "a"
are sorted by what follows the "a", which is exactly the order of the
rows that end with it. This last-to-first map, LF, sends a row to the
row of the rotation one step to the left. Starting from the row that
begins with $\$$ and following LF reads the text backwards, one
character per step, in $O(n)$ time.</p>
<p>Try it on the figure. The row that begins with the sentinel ends with
"a", so the text ends with "a". It is the first "a" of $L$, so go to the
first "a" of $F$. That row ends with "n", the first one, so go to the
first "n" of $F$. That row ends with "a", the second one. Go on like
this, and you read a, n, a, n, a, b: banana backwards.</p>

<h3 id="why-it-helps-compression">Why It Helps Compression</h3>
<p>After the transform, move-to-front recoding replaces each character
by its position in a list of recently used characters, and moves it to
the front: a run of equal characters becomes a run of zeros. On forty
copies of Dickens' opening line, the text has $4{,}160$ runs of equal
characters, its transform only $56$, and $99\%$ of the move-to-front
codes are zeros. A Huffman or arithmetic coder then spends a fraction of
a bit on each zero. bzip2 works on blocks of up to $900$ KB, and the
transform's advantage grows with the block, because more repeated
contexts land next to each other.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bwt(s) {
  t <- s + "$"
  sort the rotations of t                 # = the suffixes of t
  return the last character of each rotation, in sorted order
}

inverse_bwt(L) {
  F <- sort(L)
  LF[i] <- the position in F of the same occurrence of L[i]
  row <- the row starting with "$"; out <- ""
  repeat n - 1 times { out <- L[row] + out; row <- LF[row] }
  return out
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text to see its transform, the sorted rotations for short
texts, and how many runs and move-to-front zeros it produces.</p>
'''
demo_js = ESC + r'''

function bwRun() {
    const s = document.getElementById('bwin').value.replace(/\u0000/g, ''), out = document.getElementById('bwout');
    const L = bwt(s), back = inverseBwt(L), m = moveToFront(L), z = m.filter(x => x === 0).length;
    const show = x => escapeHtml(x.replace(/\u0000/g, '$').replace(/ /g, '␣'));
    let html = '<p style="font-family: monospace; word-break: break-all;">' + show(L) + '</p><p>' + (s.length + 1) + ' characters with the sentinel: ' + runs(s + '\u0000') + ' runs before, <b>' + runs(L) + '</b> after; ' + (m.length ? (100 * z / m.length).toFixed(0) : 0) + '% move-to-front zeros. The inverse ' + (back === s ? 'gives the text back.' : '<b>differs!</b>') + '</p>';
    if (s.length && s.length <= 16) {
        const t = s + '\u0000', rot = Array.from(t, (_, i) => t.slice(i) + t.slice(0, i)).sort();
        html += '<table class="bits">' + rot.map(r => '<tr>' + [...r].map((c, i) => '<td' + (i === 0 ? ' style="color: blue;"' : i === r.length - 1 ? ' style="color: red;"' : '') + '>' + show(c) + '</td>').join('') + '</tr>').join('') + '</table>';
    }
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>text <input type="text" id="bwin" value="banana" size="50" oninput="bwRun()" /></label>
  <button onClick="document.getElementById('bwin').value = 'it was the best of times it was the worst of times it was the age of wisdom it was the age of foolishness'; bwRun()">Dickens</button>
  <div id="bwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="http://bitsavers.informatik.uni-stuttgart.de/pdf/dec/tech_reports/SRC-RR-124.pdf">A Block-Sorting Lossless Data Compression Algorithm</a> - Burrows and Wheeler (1994), DEC SRC research report 124.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.2000.892127">Opportunistic Data Structures with Applications</a> - Ferragina and Manzini (2000), the FM-index built on the transform.</li>',
 '<li><a rel="external" href="https://sourceware.org/bzip2/">bzip2</a> - the compressor built on the transform.</li>',
 '<li><a href="../suffix-array/index.html">Suffix Arrays and LCP</a> - the sorted suffixes behind the transform.</li>',
]
page('burrows-wheeler/index.html', 'Burrows-Wheeler Transform', body, 'cores/burrows-wheeler.js', demo_js, demo_html, 'bwRun();', further)
