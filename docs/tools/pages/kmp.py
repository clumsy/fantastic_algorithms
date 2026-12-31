import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In several languages a pineapple is called ananas. Look for this word in the letters anananas. The first five fit, a n a n a. Then you expect an s, but there is an n. What now?</p>
<p>Many people go on after the five letters. Then only nas is left, and they say that it isn't there. But it is, from the third letter on. Others go back to the second letter and begin anew. That works, but they read everything twice, and in a long text with many near misses a hundred times.</p>
<p>There is a way between the two. You never go back in the text, and you don't miss anything either. All you need is a small note about the word itself, and you write it before you begin.</p>
<p>It is useful wherever letters arrive one by one and are gone afterwards, for example from a network or from a microphone.</p>
<p>I like it because the text tells you nothing new when something doesn't fit. You already know what you have just read.</p>

<h3 id="the-search">Ananas in Anananas</h3>
<p>Five letters have matched, anana. You have to push the word further to the right. By how much? Push it by one, and its beginning, anan, lies under the text nana. That can't fit. Push it by two, and its beginning ana lies under ana. That fits:</p>
<img src="img/shift.svg" alt="the text anananas and below it the word ananas twice; at first five letters match and s does not fit under n; pushed two to the right, ana still matches and then n, a, s match too"/>
<p>So you push it by two and keep three letters. You don't have to look at them again. They fit, because the <em>end</em> of what you have read is the same as the <em>beginning</em> of the word. Now compare the same n in the text once more. This time it fits, then come a and s, and you have found it.</p>
<p><b>And why not further?</b> If you push it by four, a still lies under a. That is possible too. But then you would have jumped over the place where the word stands. So always keep as many letters as possible.</p>

<h3 id="borders">The Note about the Word</h3>
<p>How many letters you may keep has nothing to do with the text. It depends only on how many have fitted. So write it down before you begin. For each piece of the word ask, what is the longest end that is also a beginning?</p>
<table class="steps words">
<thead><tr><th>what has fitted</th><th>end = beginning</th><th>you keep</th></tr></thead>
<tbody>
<tr><td>a</td><td></td><td>0</td></tr>
<tr><td>an</td><td></td><td>0</td></tr>
<tr><td>ana</td><td>a</td><td>1</td></tr>
<tr><td>anan</td><td>an</td><td>2</td></tr>
<tr><td>anana</td><td>ana</td><td class="result">3</td></tr>
<tr><td>ananas</td><td></td><td>0</td></tr>
</tbody>
</table>
<p>The whole piece itself doesn't count, or you would never move on.</p>
<p>If the next letter doesn't fit after three letters either, look at the note again. For ana it says $1$. So keep one and try again. If nothing is left at all, go on with the next letter of the text.</p>

<h3 id="computing-pi">Writing the Note</h3>
<p>For a long word you don't want to compare all ends with all beginnings. You don't have to. <b>Search for the word in itself.</b> Put it below itself, one place to the right, and go through it in exactly the same way.</p>
<p>For anan you know that two letters are kept, an. The next letter of the word is a. After the two letters an also comes an a. So the match gets one longer, and for anana it is three. If it hadn't fitted, you would have looked at the note for an, and that has been written long ago.</p>

<h3 id="how-fast">Why It Never Gets Slow</h3>
<p>Every letter of the text makes the match longer by one at most. Every time you push the word, it gets shorter. You can't come down more often than you have gone up. So for a text of a million letters there are at most two million comparisons, whatever the word is.</p>
<p>I tried it with a million times the letter a and the word that has $999$ of them and then a b. With the note it took two million comparisons, and without it a thousand million.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>In everyday texts the simple way is good enough, because words rarely fail after more than one or two letters. Otherwise:</p>
<ul>
<li><b>The letters come one by one.</b> Take this. You only have to remember a single number.</li>
<li><b>The whole text is there.</b> The <a href="../z-algorithm/index.html">Z-algorithm</a> does the same, and many find it easier to remember.</li>
<li><b>A list of a thousand words.</b> The same note for all of them at once is <a href="../aho-corasick/index.html">Aho-Corasick</a>.</li>
<li><b>Very long words.</b> Then it is faster to begin at the <em>end</em> of the word and to jump. That is what the search in your text editor does.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>After a hit, go on properly.</b> The word may come again and overlap with this one. So keep as many letters as the note says for the whole word, and don't begin anew.</p>
<p><b>Off by one.</b> The note for five letters stands in the fifth place, and if you count from zero that is number $4$. Most mistakes happen here.</p>
<p><b>The note can tell you more.</b> Take abcabcab. Its longest end that is also a beginning has five letters. Eight minus five is three, so the word repeats after every three letters.</p>
<p>In books an end that is also a beginning is a border, and the note is the prefix function or failure function. Donald Knuth, James Morris and Vaughan Pratt published it together in 1977. Morris had already used it in a text editor around 1970.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>write_note(word) {
  note[0] <- 0
  k <- 0                       # letters kept
  for i in 1 .. m - 1 {
    while k > 0 and word[i] != word[k]:
      k <- note[k - 1]
    if word[i] = word[k]: k <- k + 1
    note[i] <- k
  }
  return note
}

search(text, word) {
  k <- 0                       # letters that fit
  for each letter c of the text {
    while k > 0 and c != word[k]:
      k <- note[k - 1]         # push the word
    if c = word[k]: k <- k + 1
    if k = m {
      found it, it ends here
      k <- note[m - 1]
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Go through the search letter by letter. The word slides below the text, and the letters that fit are blue. Below each of its letters you see the note. Then put in a word of your own. Which words let you keep the most?</p>
'''
demo_js = ESC + r'''

function kmpGrowth() {
    growthChart(document.getElementById('kmpgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ t: 'a'.repeat(n), p: 'a'.repeat(n / 10 - 1) + 'b' }),
        methods: [{ name: 'with the note', run: x => kmpSearch(x.t, x.p).length, order: n => n },
                  { name: 'without it', run: x => { let c = 0; for (let i = 0; i + x.p.length <= x.t.length; i++) { let j = 0; while (j < x.p.length && x.t[i + j] === x.p[j]) j++; if (j === x.p.length) c++; } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}

const KMP_CODE = ['for each letter c of the text {', '  while c does not fit: keep what the note says', '  if c fits: one more', '  all fit: found it, keep what the note says', '}'];
let kmpPlayer = null;
function kmpDrawStep(f) {
    const text = kmpPlayer.text, p = kmpPlayer.pat, pi = kmpPlayer.pi, CW = 32, X0 = 50, n = text.length;
    const shift = f.start;
    const W = X0 + Math.max(n, shift + p.length) * CW + 10;
    let svg = '<svg viewBox="0 0 ' + W + ' 140" width="' + Math.min(W, 760) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<text x="' + (X0 - 8) + '" y="38" text-anchor="end" font-size="13" font-style="italic" fill="gray">text</text><text x="' + (X0 - 8) + '" y="80" text-anchor="end" font-size="13" font-style="italic" fill="gray">word</text>';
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
    svg += '<g transform="translate(' + (X0 - 8) + ',104)">' + '' + '</g>';
    svg += '<g transform="translate(' + (X0 + 20) + ',130)">' + '' + '</g><text x="' + (X0 + 23) + '" y="130" font-size="12" fill="blue">' + f.k + ' fit</text></svg>';
    return svg;
}
// the question before a step (player.js)
function kmpAsk(f, g) {
    if (g.line !== 1 && g.line !== 3) return null;
    const c = Player.choices(g.k, g.from > 1 ? [0, g.from - 1] : [0, 1]);
    return c && { ...c, q: g.line === 1 ? '"' + escapeHtml(kmpPlayer.text[g.i]) + '" doesn’t fit, but the ' + (g.from === 1 ? 'letter' : g.from + ' letters') + ' before it did. How many can you keep?' : 'The whole word fits. How many letters can you keep for the next time?',
        why: 'The longest end of what has fitted that is also a beginning of the word has ' + g.k + (g.k === 1 ? ' letter' : ' letters') + '. All of it doesn’t count.' };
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
    if (!p) { out.innerHTML = '<p>Which word are you looking for?</p>'; return; }
    const pi = prefixFunction(p), st = { comparisons: 0 }, hits = kmpSearch(t, p, st);
    let naive = 0;
    for (let i = 0; i + p.length <= t.length; i++) for (let j = 0; j < p.length; j++) { naive++; if (t[i + j] !== p[j]) break; }
    const cover = new Uint8Array(t.length); hits.forEach(h => cover.fill(1, h, h + p.length));
    const marked = Array.from(t).map((c, i) => cover[i] ? '<span style="color: red; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('');
    const table = '<table class="trace"><tr><th>place</th>' + Array.from(p).map((_, i) => '<td>' + i + '</td>').join('') + '</tr><tr><th>word</th>' + Array.from(p).map(c => '<td>' + escapeHtml(c) + '</td>').join('') + '</tr><tr><th>note</th>' + pi.map(v => '<td>' + v + '</td>').join('') + '</tr></table>';
    out.innerHTML = (p.length <= 40 ? table : '') + '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p><p>' + (hits.length ? 'Found ' + (hits.length === 1 ? 'once' : hits.length + ' times') + ', from place ' + hits.slice(0, 20).join(', ') + (hits.length > 20 ? ', …' : '') : 'It isn\'t in there') +
        '. That took ' + st.comparisons.toLocaleString() + ' comparisons with the note and ' + naive.toLocaleString() + ' without it.</p>';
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
  <label>text <input type="text" id="kmpst" value="anananasbananas" size="20" onchange="kmpPlay()" /></label>
  <label>word <input type="text" id="kmpsp" value="ananas" size="10" onchange="kmpPlay()" /></label>
  <div id="kmpplayer"></div>
  <label>word <input type="text" id="kmpp" value="ananas" size="16" oninput="kmpRun()" /></label>
  <button onClick="kmpWorst()">A nasty text</button><br/>
  <textarea id="kmpt" rows="3" cols="60" oninput="kmpRun()">anananas and bananas, an ananas is an ananananas</textarea>
  <div id="kmpout"></div>
  <p>The chart shows how long both take in your browser for a nasty text, only the letter a, and a word that ends in b.</p>
  <div id="kmpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0206024">Fast Pattern Matching in Strings</a> - Knuth, Morris and Pratt (1977), the original paper.</li>',
 '<li><a href="../z-algorithm/index.html">Z-Algorithm</a> - the same linear-time matching from a different array.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/string/prefix-function.html">Prefix function</a> - cp-algorithms, with applications such as counting prefix occurrences and string compression.</li>',
]
page('kmp/index.html', 'Knuth-Morris-Pratt', body, 'cores/kmp.js', demo_js, demo_html, 'kmpRun(); kmpPlay(); kmpGrowth();', further)
