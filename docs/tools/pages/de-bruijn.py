import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A door opens as soon as the last four digits typed are the right ones.
Trying all $10{,}000$ codes one after the other takes $40{,}000$ key
presses. But the end of one code can be the beginning of the next. How few
presses are enough? $10{,}003$.</p>
<p>The trick is to type a de Bruijn sequence. These are cyclic sequences over an
alphabet of $k$ symbols in which every word of length $n$ appears
exactly once as a window of $n$ consecutive symbols. There are $k^n$
words, so the sequence has length $k^n$, the least possible. Written
out straight, with its first $n - 1$ symbols repeated at the end, it is
the shortest string containing every word. In
programming the binary ones index bits (below), and de Bruijn graphs
are how genome assemblers stitch together overlapping DNA reads. Nicolaas
de Bruijn counted them in 1946; Camille Flye Sainte-Marie had already
counted the binary ones in 1894. I like them because the smallest one is just the Lyndon words of
<a href="../lyndon-factorization/index.html">Lyndon Factorization</a> written in order.</p>

<h3 id="the-de-bruijn-graph">The de Bruijn Graph</h3>
<p>Make a vertex for each word of length $n - 1$ and, for each word of
length $n$, an edge from its first $n - 1$ symbols to its last $n - 1$.
Every vertex has $k$ edges out (append a symbol) and $k$ in (prepend
one), and the graph is connected, so it has an Eulerian circuit, as in <a href="../eulerian-tour/index.html">Eulerian Tours</a>. Walking it
and writing down the symbol each edge appends gives every length-$n$ word
once, as consecutive windows:</p>
<img src="img/graph.svg" alt="the de Bruijn graph on 00, 01, 10, 11 with an edge for each 3-bit word, and the sequence 00010111 with its eight cyclic windows 000, 001, 010, 101, 011, 111, 110, 100" style="display: block; width: 92%; margin: 2em auto;"/>
<p>Stand at $01$, for example. Append $0$, and you have completed the word
$010$ and stand at $10$. Append $1$ instead, and you have completed $011$
and stand at $11$. Every word is one road, so using each road once writes
each word once.</p>
<p>Hierholzer's algorithm finds the circuit in $O(k^n)$ time, but needs
a table of the $k^{n-1}$ vertices.</p>

<h3 id="lyndon-words">Lyndon Words</h3>
<p>A <em>Lyndon word</em> is a nonempty word that is strictly smaller,
in lexicographic order, than every rotation of itself, such as
$0001$, $0011$ or $01$. Fredricksen, Kessler and Maiorana showed that
writing down, in lexicographic order, every Lyndon word over the
alphabet whose length divides $n$ gives a de Bruijn sequence, and the
smallest one. For $k = 2$, $n = 3$ the Lyndon words of length $1$ or $3$
are $0, 001, 011, 1$, and $0 \cdot 001 \cdot 011 \cdot 1 = 00010111$.</p>
<p>Duval's algorithm lists Lyndon words of length up to $n$ in order
with constant work per word on average: keep the current word in an
array, and to get the next one extend it periodically to length $n$,
drop trailing copies of the largest symbol, and increase the last
symbol by one. The demo uses the recursive form of this generator,
which writes the sequence out directly in $O(k^n)$ time with $O(n)$
memory beyond the output.</p>

<h3 id="indexing-a-bit">Indexing a Bit</h3>
<p>The binary de Bruijn sequence $\texttt{0x077CB531}$, $32$ bits that
contain every $5$-bit word once, finds the position of the lowest set bit
of a word $x$ without a loop. $x \mathbin{\&} {-x}$ keeps only that bit,
$2^i$. Multiplying the sequence by $2^i$ shifts it left by $i$, so its
top $5$ bits are the window starting at position $i$, a different one
for each $i$ since the sequence starts with $00000$. A $32$-entry table
maps the window back to $i$. Leiserson, Prokop and Randall described the
trick in 1998. Chess engines built on bitboards use it where no fast
bit-scan instruction is available.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code checked both constructions on $40$ alphabets and
orders up to $4{,}000$ windows: each window appeared exactly once. It
compared the FKM sequence with every binary de Bruijn sequence of orders
$3$ and $4$, and it was the smallest. The lowest-bit trick was right on
all $32$ powers of two and $20{,}000$ random words.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>de_bruijn(k, n) {         # FKM, recursive form
  a[0 .. n] <- 0; out <- []
  db(t, p) {
    if t > n {
      if n mod p = 0: append a[1 .. p] to out
      return
    }
    a[t] <- a[t - p]; db(t + 1, p)
    for j = a[t - p] + 1 .. k - 1 {
      a[t] <- j; db(t + 1, t)
    }
  }
  db(1, 1); return out
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can choose an alphabet and a word length. The demo writes
out the smallest de Bruijn sequence, as a straight string that contains
every word once, and finds where a word of your choice appears in it.</p>
'''
demo_js = ESC + r'''

function dbRun() {
    const out = document.getElementById('dbout'), alpha = [...new Set([...document.getElementById('dba').value.replace(/\s/g, '')])], n = Math.floor(+document.getElementById('dbn').value);
    const k = alpha.length;
    if (k < 1 || !(n >= 1)) { out.textContent = 'Give at least one symbol and a length of 1 or more.'; return; }
    if (k ** n > 200000) { out.textContent = k + '^' + n + ' = ' + (k ** n).toLocaleString('en-US') + ' words is too many for the demo; keep it under 200,000.'; return; }
    const seq = deBruijn(k, n), str = seq.map(i => alpha[i]).join(''), straight = str + str.slice(0, n - 1);
    const word = document.getElementById('dbw').value.replace(/\s/g, '');
    let find = '';
    if (word) {
        if (word.length !== n || [...word].some(c => !alpha.includes(c))) find = '<p>"' + escapeHtml(word) + '" is not a word of length ' + n + ' over this alphabet.</p>';
        else { const at = straight.indexOf(word); find = '<p>"' + escapeHtml(word) + '" starts at position ' + at + ' (counting from 0).</p>'; }
    }
    const shown = straight.length > 3000 ? straight.slice(0, 3000) + '…' : straight;
    const at = word && word.length === n ? straight.indexOf(word) : -1;
    const html = at >= 0 && at + n <= 3000 ? escapeHtml(shown.slice(0, at)) + '<mark>' + escapeHtml(shown.slice(at, at + n)) + '</mark>' + escapeHtml(shown.slice(at + n)) : escapeHtml(shown);
    out.innerHTML = '<p>' + k + '<sup>' + n + '</sup> = ' + seq.length.toLocaleString('en-US') + ' words; the straight string has ' + straight.length.toLocaleString('en-US') + ' symbols.</p>' + find +
        '<p style="font-family: monospace; word-break: break-all; line-height: 1.4;">' + html + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>alphabet <input id="dba" size="12" value="0123456789"/></label>
  <label>length n <input id="dbn" size="3" value="3"/></label>
  <label>find <input id="dbw" size="8" value="314"/></label>
  <button onClick="dbRun()">Write it out</button>
  <div id="dbout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0012-365X(78)90002-X">Necklaces of Beads in k Colors and k-ary de Bruijn Sequences</a> - Fredricksen and Maiorana (1978).</li>',
 '<li>A Combinatorial Problem - de Bruijn (1946), Proceedings of the Koninklijke Nederlandse Akademie van Wetenschappen 49.</li>',
 '<li>Using de Bruijn Sequences to Index a 1 in a Computer Word - Leiserson, Prokop and Randall (1998), MIT technical report.</li>',
]
page('de-bruijn/index.html', 'De Bruijn Sequences', body, 'cores/de-bruijn.js', demo_js, demo_html, 'dbRun();', further)
