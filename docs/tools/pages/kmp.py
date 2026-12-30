import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for ababaca in a text. Five letters match, ababa, and
the sixth doesn't. Do you have to go back and read those letters again?
No. You know what they were: ababa.</p>
<p>The Knuth-Morris-Pratt algorithm builds a whole search on this. It
never moves backwards in the text, and makes at most $2n$ character comparisons for
a text of length $n$. The simple method can need $nm$ for a pattern of
length $m$. All it needs is one array computed from the pattern alone.
I'm fond of it because that array, the <em>prefix function</em>,
turns up again in string periodicity, in the least rotation of a
cyclic string and in many contest problems.</p>

<h3 id="borders">Borders</h3>
<p>A <em>border</em> of a string is a proper prefix that is also a
suffix. The prefix function $\pi[i]$ is the length of the longest
border of $p[0..i]$. For the pattern "ababaca":</p>
<img src="img/prefix.svg" alt="the pattern ababaca with its prefix function 0 0 1 2 3 0 1" style="display: block; width: 65%; margin: 2em auto;"/>
<p>$\pi[4] = 3$ because "ababa" starts and ends with "aba" (the two
blue brackets), and no longer border exists.</p>

<h3 id="the-search">The Search</h3>
<p>Slide the pattern along the text, keeping $k$, the number of pattern
characters currently matched. On a match, $k$ grows by one. On a
mismatch after $k$ matched characters, the text just read ends with
$p[0..k-1]$. Any shorter alignment that could still match must start
with a border of that prefix, and the longest is $\pi[k-1]$. So $k$
falls back to $\pi[k-1]$ and the same text character is compared again,
with no text re-read:</p>
<img src="img/shift.svg" alt="after matching ababa and failing on c, the pattern shifts by two and keeps aba matched" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Here "ababa" matched at position $4$ and then text character $9$,
an "a", failed against "c". Falling back to $k = \pi[4] = 3$ shifts the
pattern by $2$ with "aba" already known to match. That fails too ("a"
against "b"), so $k$ falls to $\pi[2] = 1$, then to $\pi[0] = 0$, where
"a" finally matches.</p>
<p>Each text step raises $k$ by at most one, and each fallback lowers
it. You can't go down more steps than you have climbed, so the fallbacks
over the whole text number at most $n$. On a text
of $10^6$ copies of "a" and the pattern "a" $\times 999$ followed by
"b", KMP made $1{,}999{,}001$ comparisons. The naive search made
$999{,}001{,}000$.</p>

<h3 id="computing-pi">Computing $\pi$</h3>
<p>The prefix function is computed by running the same search with the
pattern against itself. If $\pi[i-1] = k$ and $p[i] = p[k]$, the border
grows: $\pi[i] = k + 1$. Otherwise fall back to $k = \pi[k-1]$ and try
again. The same counting argument gives $O(m)$ time.</p>

<h3 id="the-automaton">The Automaton</h3>
<p>Following fallbacks ahead of time for every character of the
alphabet gives a deterministic automaton with states $0$ to $m$, where
state $k$ means "$k$ characters matched". Forward edges (black) extend
the match; gray edges are where a mismatch lands; every edge not drawn
goes to state $0$:</p>
<img src="img/automaton.svg" alt="the matching automaton for ababaca over the alphabet a, b, c" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The automaton reads one character per step with no fallback loop, at
the cost of an $(m+1) \times |\Sigma|$ table. KMP's array is the
compressed form of it, which is why it needs no alphabet at all.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>prefix_function(p) {
  pi[0] <- 0; k <- 0
  for i in 1 .. m-1 {
    while k > 0 and p[i] != p[k]: k <- pi[k-1]
    if p[i] = p[k] then k <- k + 1
    pi[i] <- k
  }
  return pi
}

search(text, p) {
  k <- 0
  for i in 0 .. n-1 {
    while k > 0 and text[i] != p[k]: k <- pi[k-1]
    if text[i] = p[k] then k <- k + 1
    if k = m { report i - m + 1; k <- pi[k-1] }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the search below, one character comparison at a time:
the pattern slides under the text, matched characters are blue, the
current text character is outlined, and the highlighted line is the
pseudocode being run. Then search any pattern in any text, with the
prefix function and a count of comparisons against the naive
search.</p>
'''
demo_js = ESC + r'''

function kmpGrowth() {
    growthChart(document.getElementById('kmpgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ t: 'a'.repeat(n), p: 'a'.repeat(n / 10 - 1) + 'b' }),
        methods: [{ name: 'KMP', run: x => kmpSearch(x.t, x.p).length, order: n => n },
                  { name: 'naive', run: x => { let c = 0; for (let i = 0; i + x.p.length <= x.t.length; i++) { let j = 0; while (j < x.p.length && x.t[i + j] === x.p[j]) j++; if (j === x.p.length) c++; } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}

const KMP_CODE = ['for i in 0 .. n-1 {', '  while k > 0 and text[i] != p[k]: k <- pi[k-1]', '  if text[i] = p[k] then k <- k + 1', '  if k = m { report i - m + 1; k <- pi[k-1] }', '}'];
let kmpPlayer = null;
function kmpDrawStep(f) {
    const text = kmpPlayer.text, p = kmpPlayer.pat, pi = kmpPlayer.pi, CW = 32, X0 = 50, n = text.length;
    const shift = f.start;
    const W = X0 + Math.max(n, shift + p.length) * CW + 10;
    let svg = '<svg viewBox="0 0 ' + W + ' 140" width="' + Math.min(W, 760) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<text x="' + (X0 - 8) + '" y="38" text-anchor="end" font-size="13" font-style="italic" fill="gray">text</text><text x="' + (X0 - 8) + '" y="80" text-anchor="end" font-size="13" font-style="italic" fill="gray">p</text>';
    const hit = new Uint8Array(n); f.hits.forEach(h => hit.fill(1, h, h + p.length));
    for (let j = 0; j < n; j++) {
        const cur = j === f.i;
        svg += '<text x="' + (X0 + j * CW + CW / 2) + '" y="14" text-anchor="middle" font-size="9" fill="gray">' + j + '</text>';
        svg += '<rect x="' + (X0 + j * CW) + '" y="20" width="' + CW + '" height="' + CW + '" fill="' + (hit[j] ? '#dff2dd' : 'white') + '" stroke="' + (cur ? 'red' : 'black') + '" stroke-width="' + (cur ? 2.5 : 1) + '"/>';
        svg += '<text x="' + (X0 + j * CW + CW / 2) + '" y="38" text-anchor="middle" font-size="18" fill="black">' + escapeHtml(text[j]) + '</text>';
    }
    for (let q = 0; q < p.length; q++) {
        const x = X0 + (shift + q) * CW, matched = q < f.k;
        svg += '<rect x="' + x + '" y="62" width="' + CW + '" height="' + CW + '" fill="' + (matched ? '#dde8ff' : 'white') + '" stroke="black"/>';
        svg += '<text x="' + (x + CW / 2) + '" y="80" text-anchor="middle" font-size="18" fill="' + (matched ? 'blue' : 'black') + '">' + escapeHtml(p[q]) + '</text>';
        svg += '<text x="' + (x + CW / 2) + '" y="104" text-anchor="middle" font-size="10" fill="gray">' + pi[q] + '</text>';
    }
    svg += '<g transform="translate(' + (X0 - 8) + ',104)">' + /*math 11 gray end \pi*/'' + '</g>';
    svg += '<g transform="translate(' + (X0 + 20) + ',130)">' + /*math 12 blue end k=*/'' + '</g><text x="' + (X0 + 23) + '" y="130" font-size="12" fill="blue">' + f.k + ' matched</text></svg>';
    return svg;
}
// the question before a step (player.js)
function kmpAsk(f, g) {
    if (g.line !== 1 && g.line !== 3) return null;
    const c = Player.choices(g.k, g.from > 1 ? [0, g.from - 1] : [0, 1]);
    return c && { ...c, q: g.line === 1 ? '"' + escapeHtml(kmpPlayer.text[g.i]) + '" doesn’t fit, but the ' + (g.from === 1 ? 'character' : g.from + ' characters') + ' before it did. How many can stay matched?' : 'The whole pattern matched. How many characters can stay matched for the next time?',
        why: 'π[' + (g.from - 1) + '] = ' + g.k + ' is the length of the longest ending of what has matched, not counting all of it, that is also a beginning of the pattern.' };
}

function kmpPlay() {
    const text = document.getElementById('kmpst').value.slice(0, 40), pat = document.getElementById('kmpsp').value.slice(0, 12);
    if (!pat) return;
    const r = kmpSteps(text, pat);
    if (!kmpPlayer) kmpPlayer = new Player(document.getElementById('kmpplayer'), { code: KMP_CODE, frames: [], draw: kmpDrawStep, ask: kmpAsk });
    kmpPlayer.text = text; kmpPlayer.pat = pat; kmpPlayer.pi = r.pi;     // read by kmpDrawStep
    kmpPlayer.load(r.frames);
}


function kmpRun() {
    const p = document.getElementById('kmpp').value, t = document.getElementById('kmpt').value;
    const out = document.getElementById('kmpout');
    if (!p) { out.innerHTML = '<p>enter a pattern</p>'; return; }
    const pi = prefixFunction(p), st = { comparisons: 0 }, hits = kmpSearch(t, p, st);
    let naive = 0;
    for (let i = 0; i + p.length <= t.length; i++) for (let j = 0; j < p.length; j++) { naive++; if (t[i + j] !== p[j]) break; }
    const cover = new Uint8Array(t.length); hits.forEach(h => cover.fill(1, h, h + p.length));
    const marked = Array.from(t).map((c, i) => cover[i] ? '<span style="color: red; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('');
    const table = '<table class="trace"><tr><th>i</th>' + Array.from(p).map((_, i) => '<td>' + i + '</td>').join('') + '</tr><tr><th>p</th>' + Array.from(p).map(c => '<td>' + escapeHtml(c) + '</td>').join('') + '</tr><tr><th>π</th>' + pi.map(v => '<td>' + v + '</td>').join('') + '</tr></table>';
    out.innerHTML = (p.length <= 40 ? table : '') + '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p><p>' + hits.length + ' matches' + (hits.length ? ' at ' + hits.slice(0, 20).join(', ') + (hits.length > 20 ? ', …' : '') : '') +
        '. Comparisons: KMP ' + st.comparisons.toLocaleString() + ', naive ' + naive.toLocaleString() + '.</p>';
}
function kmpWorst() {
    document.getElementById('kmpt').value = 'a'.repeat(2000);
    document.getElementById('kmpp').value = 'a'.repeat(99) + 'b';
    kmpRun();
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<script src="../player.js"></script>
<div id="demo">
  <label>text <input type="text" id="kmpst" value="abababcabababcaab" size="24" onchange="kmpPlay()" /></label>
  <label>pattern <input type="text" id="kmpsp" value="ababcab" size="10" onchange="kmpPlay()" /></label>
  <div id="kmpplayer"></div>
  <label>pattern <input type="text" id="kmpp" value="ababaca" size="16" oninput="kmpRun()" /></label>
  <button onClick="kmpWorst()">Naive worst case</button><br/>
  <textarea id="kmpt" rows="3" cols="60" oninput="kmpRun()">bacbababaabcbababacababacabab</textarea>
  <div id="kmpout"></div>
  <p>The growth chart times both methods on the naive worst case: a text of n letters a, and a pattern of n/10 letters ending in b, at three sizes, in this browser.</p>
  <div id="kmpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0206024">Fast Pattern Matching in Strings</a> - Knuth, Morris and Pratt (1977), the original paper.</li>',
 '<li><a href="../z-algorithm/index.html">Z-Algorithm</a> - the same linear-time matching from a different array.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/string/prefix-function.html">Prefix function</a> - cp-algorithms, with applications such as counting prefix occurrences and string compression.</li>',
]
page('kmp/index.html', 'Knuth-Morris-Pratt', body, 'cores/kmp.js', demo_js, demo_html, 'kmpRun(); kmpPlay(); kmpGrowth();', further)
