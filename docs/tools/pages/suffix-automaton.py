import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A text of a million letters has about five hundred billion substrings,
far too many to list. Yet there is a small map, with fewer than two
million points, on which you can trace every one of them letter by letter,
and nothing else.</p>
<p>The map is the suffix automaton: the smallest finite
automaton that accepts exactly the substrings of a string $s$. It has at
most $2n - 1$ states and $3n - 4$ transitions for a string of length $n$,
although $s$ can have $n(n + 1)/2$ substrings, and it is built one
character at a time in $O(n)$. Once built, it says whether a word occurs
in $s$ and how often, counts the distinct substrings, and finds the
longest substring shared with another text, each in time linear in the
question. Blumer and coauthors described it in 1985. I'm fond of it
because states are not substrings but classes of them, grouped by where
they end, and that one idea is what keeps the automaton small.</p>

<h3 id="end-positions">End Positions</h3>
<p>Every substring of $s$ ends at some set of positions. In
$\text{abcbc}$, counting positions from $1$, "c" and "bc" both end at
positions $3$ and $5$, while "b" ends at $2$ and $4$. Substrings with the same set of end positions can be
treated alike, since any extension that works for one works for the
others, and each such class becomes one state. A class is always a
group of suffixes of its longest member, of every length down to some
shortest one. Following a character from a state leads to the class of
the extended strings. The <em>suffix link</em> of a state points to the
class of the next shorter suffix, the first one that ends in more
places:</p>
<img src="img/automaton.svg" alt="the suffix automaton of abcbc: eight states labelled with their classes of substrings, solid transitions, dashed red suffix links, and the double-circled states that accept suffixes" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The double circles mark the states of the suffixes of $s$. Reading
any substring from the start state leads to its class, and reading
anything else falls off the automaton.</p>

<h3 id="adding-a-character">Adding a Character</h3>
<p>Appending $c$ to $s$ creates one new state for the new whole string.
The new suffixes ending in $c$ are found by walking the suffix links
from the old last state: every state without a $c$-transition gets one
to the new state. The walk stops at the first state $p$ that already has
a $c$-transition, to some $q$.</p>
<p>If $q$'s strings are exactly those of $p$
plus $c$, the new state's suffix link is $q$. Otherwise $q$ mixes strings
that now end at the new position with longer ones that don't, so $q$ is
split: a <em>clone</em> takes the shorter strings, and the transitions
that led to $q$ along the rest of the walk are redirected to the clone.
It happens when the last c of abcbc arrives. Until then "c", "bc" and
"abc" all ended at position $3$ only and shared a state. Now "c" and "bc"
end at position $5$ as well, and "abc" doesn't, so the two move out into a
state of their own.</p>
<p>At most two states are added per character, which gives the $2n - 1$
bound, and an amortised argument on the length of the suffix-link path
shows the whole construction is $O(n)$ for a fixed alphabet.</p>
<p>A state $v$ holds $\text{len}(v) - \text{len}(\text{link}(v))$
substrings, so summing that over all states counts the distinct
substrings without listing them. The state of "c" and "bc" holds
$2 - 0 = 2$, and all states of abcbc together hold $12$.</p>
<p>Passing a count of $1$ for every prefix
up the suffix links, longest first, gives every state the number of
times its substrings occur. On a million random DNA letters, the demo's
code built $1{,}623{,}029$ states, $1.62n$, and counted $5.000 \times
10^{11}$ distinct substrings.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>extend(c) {
  cur <- new state with len(last) + 1
  p <- last
  while p exists and p has no c-transition { p.c <- cur; p <- link(p) }
  if p does not exist then link(cur) <- start
  else {
    q <- p.c
    if len(p) + 1 = len(q) then link(cur) <- q
    else {
      clone <- copy of q with len(p) + 1
      while p exists and p.c = q { p.c <- clone; p <- link(p) }
      link(q) <- clone; link(cur) <- clone
    }
  }
  last <- cur
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Build the automaton of a text, then count a pattern's occurrences or
find the longest substring it shares with a second text. The table lists
each state's longest string, the length it covers and its suffix
link.</p>
'''
demo_js = ESC + r'''

let saA = null, saS = '';
function saBuild() {
    saS = document.getElementById('sas').value;
    saA = suffixAutomaton(saS);
    const rows = [], n = saA.len.length;
    const longest = new Array(n).fill('');
    if (saS.length <= 30) for (let i = 0; i < saS.length; i++) {      // walk every substring to its state: the longest one names it
        let v = 0;
        for (let j = i; j < saS.length; j++) { v = saA.next[v].get(saS[j]); if (j + 1 - i > longest[v].length) longest[v] = saS.slice(i, j + 1); }
    }
    for (let v = 0; v < Math.min(n, 40); v++) rows.push('<tr><td>' + v + '</td><td style="font-family: monospace;">' + (v ? escapeHtml(longest[v] || '…') : 'ε') + '</td><td>' + (v ? (saA.len[saA.link[v]] + 1) + '–' + saA.len[v] : '0') + '</td><td>' + (v ? saA.link[v] : '–') + '</td><td>' + (v ? saA.cnt[v] : '') + '</td></tr>');
    document.getElementById('saout').innerHTML = '<p>' + saS.length.toLocaleString() + ' characters: <b>' + n.toLocaleString() + ' states</b> and ' + transitionCount(saA).toLocaleString() + ' transitions (at most ' + Math.max(1, 2 * saS.length - 1) + ' and ' + Math.max(0, 3 * saS.length - 4) + '), ' + distinctSubstrings(saA).toLocaleString() + ' distinct substrings.</p>' +
        (saS.length <= 30 ? '<table class="trace"><tr><th>state</th><th>longest string</th><th>lengths</th><th>link</th><th>occurrences</th></tr>' + rows.join('') + '</table>' : '');
    saQuery();
}
function saQuery() {
    const p = document.getElementById('sap').value, t = document.getElementById('sat').value;
    const lcs = longestCommonSubstring(saA, t);
    document.getElementById('saq').textContent = '"' + p + '" occurs ' + occurrences(saA, p) + ' time' + (occurrences(saA, p) === 1 ? '' : 's') + '. Longest substring shared with the second text: "' + lcs + '" (' + lcs.length + ' characters).';
}
function saGrowth() {
    growthChart(document.getElementById('sagrowth'), { sizes: [300, 1000, 3000],
        make: n => Array.from({ length: n }, () => 'acgt'[Math.floor(Math.random() * 4)]).join(''),
        methods: [{ name: 'suffix automaton', run: s => distinctSubstrings(suffixAutomaton(s)), order: n => n },
                  { name: 'a set of every substring', run: s => { const set = new Set(); for (let i = 0; i < s.length; i++) for (let j = i + 1; j <= s.length; j++) set.add(s.slice(i, j)); return set.size; }, order: n => n * n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>text <input type="text" id="sas" value="abcbc" size="30" oninput="saBuild()" /></label><br/>
  <label>pattern <input type="text" id="sap" value="bc" size="10" oninput="saQuery()" /></label>
  <label>second text <input type="text" id="sat" value="cbcab" size="18" oninput="saQuery()" /></label>
  <div id="saout"></div>
  <p id="saq"></p>
  <p>The growth chart counts the distinct substrings of $n$ random DNA letters with the automaton and by putting every substring into a set, which takes $O(n^2)$ substrings of up to $n$ characters each.</p>
  <div id="sagrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0304-3975(85)90157-4">The Smallest Automaton Recognizing the Subwords of a Text</a> - Blumer, Blumer, Haussler, Ehrenfeucht, Chen and Seiferas (1985).</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/string/suffix-automaton.html">Suffix Automaton</a> - cp-algorithms, with proofs of the bounds and many applications.</li>',
 '<li><a href="../suffix-array/index.html">Suffix Arrays and LCP</a> - the other classic index of all substrings.</li>',
 '<li><a href="../aho-corasick/index.html">Aho-Corasick</a> - failure links that play the role of suffix links for many patterns.</li>',
]
page('suffix-automaton/index.html', 'Suffix Automata', body, 'cores/suffix-automaton.js', demo_js, demo_html, 'saBuild(); saGrowth();', further)
