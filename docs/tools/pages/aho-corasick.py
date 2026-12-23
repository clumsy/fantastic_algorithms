import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A virus scanner knows ten thousand suspicious strings and has a
gigabyte to check. Searching for them one at a time means reading the
gigabyte ten thousand times. The Aho-Corasick algorithm reads it
once.</p>
<p>It finds every occurrence of many patterns in a text in a single
pass, in time proportional to the text plus the number of matches,
however many patterns there are. It powers <code>fgrep</code>, virus
scanners and intrusion-detection systems. I'm fond of it because it is
<a href="../kmp/index.html">Knuth-Morris-Pratt</a> generalised from one
pattern to a whole dictionary, and the generalisation is a trie.</p>

<h3 id="the-trie">The Trie</h3>
<p>Put all the patterns in a trie: a tree whose edges are labelled with
characters, so that every node stands for a prefix of some pattern.
Reading the text means walking down the trie one character at a time.
Here are the patterns he, she, his and hers; pattern nodes are
blue:</p>
<img src="img/automaton.svg" alt="the trie of he, she, his and hers with failure and output links" style="display: block; width: 70%; margin: 2em auto;"/>
<p>The trouble starts when the next character has no edge. Starting
again from the root after every failure would re-read text, as the naive
search does.</p>

<h3 id="failure-links">Failure Links</h3>
<p>Give every node a <em>failure link</em> (gray, dashed) to the node
for the longest proper suffix of its string that is also in the trie;
links to the root $\varepsilon$ are not drawn.</p>
<p>Say the text is "shers". After "she" comes an r, and <em>she</em> has
no edge for it. But "she" ends with "he", which is in the trie too, and
<em>he</em> does have an edge for r. So the walk goes on at
<em>her</em>, and no letter is read twice.</p>
<p>In general, when no edge matches,
follow failure links until one does. Nothing is lost: the text read so
far ends with the current node's string, so any match still in
progress must end with one of its suffixes, and the failure link jumps
to the longest one. This is exactly the KMP prefix function, defined
on a trie instead of a single string.</p>
<p>The links are computed breadth-first. For a node $u$ reached from
$v$ by character $c$, follow failure links from $v$ until a node has a
$c$ edge; its child is $u$'s failure target. Breadth-first order makes
sure every shorter string's link is already known.</p>

<h3 id="output-links">Output Links</h3>
<p>One state can end several patterns at once. After reading "ushe",
the walk is at <em>she</em>, but "he" also just ended. Patterns ending
here are the current node and the pattern nodes on its failure chain.
An <em>output link</em> (red, dotted) points from each node to the
nearest pattern node on that chain, so the matches at each position are
listed by hopping only between patterns. Here <em>she</em>'s output
link points to <em>he</em>, and reading "ushers" reports she and he
ending at position $3$ and hers ending at position $5$.</p>
<p>Each text character costs one edge plus some failure hops, and as in
KMP the hops are paid for by earlier steps down the trie, so the search
is linear in the text plus the number of matches. With $10{,}000$ random
patterns of $4$ to $9$ letters, the demo's code built a trie of
$43{,}278$ nodes in $28$ milliseconds and scanned $10^6$ characters in
$97$; running <code>indexOf</code> for $100$ of the patterns took
$58$ milliseconds, so all $10{,}000$ would take about $6$ seconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(patterns) {
  insert every pattern into a trie
  for each node u, child of v by character c, in breadth-first order {
    let f = fail(v)
    while f is not the root and f has no edge c: f <- fail(f)
    fail(u) <- child(f, c) if it exists and is not u, else the root
    out(u) <- fail(u) if fail(u) ends a pattern, else out(fail(u))
  }
}

search(text) {
  v <- root
  for i, c in text {
    while v is not the root and v has no edge c: v <- fail(v)
    v <- child(v, c), or the root
    for u in v (if it ends a pattern), out(v), out(out(v)), ...: report (i, u)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the patterns and the text. The matches are
highlighted, and the table shows the state after each character.</p>
'''
demo_js = ESC + r'''

function acRun() {
    const pats = document.getElementById('acpats').value.split(/[\s,]+/).filter(Boolean), text = document.getElementById('actext').value, out = document.getElementById('acout');
    if (!pats.length) { out.innerHTML = '<p>enter some patterns</p>'; return; }
    const ac = new AhoCorasick(pats), trace = [], hits = ac.search(text, trace);
    const strOf = []; strOf[0] = '';
    const q = [0]; for (let i = 0; i < q.length; i++) for (const [c, u] of ac.next[q[i]]) { strOf[u] = strOf[q[i]] + c; q.push(u); }
    const cover = new Uint8Array(text.length);
    hits.forEach(([e, i]) => cover.fill(1, e - pats[i].length + 1, e + 1));
    const marked = Array.from(text).map((c, i) => cover[i] ? '<span style="color: red; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('');
    let table = '';
    if (text.length <= 40) {
        table = '<table class="trace"><tr><th>i</th>' + Array.from(text).map((_, i) => '<td>' + i + '</td>').join('') + '</tr><tr><th>char</th>' + Array.from(text).map(c => '<td>' + escapeHtml(c) + '</td>').join('') +
            '</tr><tr><th>state</th>' + trace.map(v => '<td style="font-family: monospace;">' + (escapeHtml(strOf[v]) || 'ε') + '</td>').join('') + '</tr></table>';
    }
    out.innerHTML = '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p>' + table + '<p>' + ac.next.length + ' trie nodes. ' + hits.length + ' matches: ' +
        hits.slice(0, 40).map(([e, i]) => escapeHtml(pats[i]) + ' at ' + (e - pats[i].length + 1)).join(', ') + (hits.length > 40 ? ', …' : '') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>patterns <input type="text" id="acpats" value="he she his hers" size="40" oninput="acRun()" /></label><br/>
  <label>text <input type="text" id="actext" value="ushers and his heresy" size="40" oninput="acRun()" /></label>
  <div id="acout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360825.360855">Efficient String Matching: An Aid to Bibliographic Search</a> - Aho and Corasick (1975), the original paper.</li>',
 '<li><a rel="external" href="https://compiler.club/aho-corasick/">Aho-Corasick</a> - compiler.club, the post whose style this blog follows.</li>',
 '<li><a href="../kmp/index.html">Knuth-Morris-Pratt</a> - the single-pattern version of failure links.</li>',
]
page('aho-corasick/index.html', 'Aho-Corasick', body, 'cores/aho-corasick.js', demo_js, demo_html, 'acRun();', further)
