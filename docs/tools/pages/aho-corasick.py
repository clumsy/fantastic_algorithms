import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a list of ten thousand suspicious words and a book. Does any of them appear in it? You could take the first word and read the whole book, then the second word and read it again. After ten thousand times you would be done.</p>
<p>But you can also look for all words at the same time. Then you read the book once, letter by letter, and never go back. Whether there are ten words or ten thousand makes no difference.</p>
<p>Virus scanners do that with files, and filters with messages. With ten thousand words and a million letters my computer needed a tenth of a second. One word after the other would have taken six seconds.</p>
<p>I like it because nothing is thrown away. If a word doesn't work out, the last letters are often the beginning of another.</p>

<h3 id="the-trie">Four Words</h3>
<p>We look for he, she, his and hers. Words that begin alike share their way. So the four words become a map:</p>
<img src="img/automaton.svg" alt="a map of beginnings; from the start one way goes h, he, her, hers, with a side way hi, his, and another goes s, sh, she; the four words are blue; dashed arrows lead from sh to h, from she to he, and from his and hers to s"/>
<p>You stand at the start and read the text. With each letter you go one step along the map. When you reach a blue place, you have found a word.</p>

<h3 id="failure-links">What If You Can't Go On?</h3>
<p>The text is "ushers". After s, h and e you stand at "she". Now comes an r. From "she" there is no way with an r. Do you have to start again?</p>
<p>No. You have just read "she", and that ends with "he". This is on the map as well, and from there you can go on with an r. So jump to "he" and from there to "her". The dashed arrows show where to jump. <b>They always lead to the longest ending that is on the map too:</b></p>
<table class="steps words">
<thead><tr><th>letter</th><th>you go</th><th>found</th></tr></thead>
<tbody>
<tr><td>u</td><td>stay at the start</td><td></td></tr>
<tr><td>s</td><td>s</td><td></td></tr>
<tr><td>h</td><td>sh</td><td></td></tr>
<tr><td>e</td><td>she</td><td class="result">she, he</td></tr>
<tr><td>r</td><td>jump to he, then her</td><td></td></tr>
<tr><td>s</td><td>hers</td><td class="result">hers</td></tr>
</tbody>
</table>
<p>Six letters read, three words found, and not a single letter was read twice.</p>
<p>If there is no way from the place you jumped to either, you jump once more. In the end you are back at the start.</p>

<h3 id="output-links">Two Words at Once</h3>
<p>Look at the fourth row. When you get to "she", the word "he" has ended too, because it is inside "she". So you must not only look whether your own place is blue. Follow the dashed arrows as well, and see which blue places you come past.</p>
<p>So that you needn't look at the places in between, each place remembers the next blue one on this way.</p>

<h3 id="how-to-find-the-arrows">How Do You Find the Arrows?</h3>
<p>Go from the start outwards, first all places with one letter, then those with two, and so on. Say you need the arrow for "she". You already know the one for "sh". It leads to "h". Is there a way from "h" with an e? Yes, to "he". So the arrow leads there.</p>
<p>If there were none, you would follow the arrow of "h" and try again. An arrow always leads to a shorter beginning. That is why it is ready when you need it.</p>
<p>And why is it so quick in the end? Each letter takes you at most one step further away from the start. Each jump brings you back by at least one. So you can't jump more often than there are letters.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what stays the same, the words or the text:</p>
<ul>
<li><b>Many words, and always new texts.</b> Take this.</li>
<li><b>Just one word.</b> Then the map is a single line, and it becomes <a href="../kmp/index.html">the search that never goes back</a>.</li>
<li><b>All words have the same length.</b> Then <a href="../rabin-karp/index.html">one number for each piece of text</a> is simpler.</li>
<li><b>The text stays the same, and people ask for ever new words.</b> Then prepare the text, not the words. See <a href="../suffix-array/index.html">all endings in order</a>.</li>
<li><b>The words may contain mistakes.</b> See <a href="../bitap/index.html">searching with bits</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>There can be a great many finds.</b> If you look for a, aa and aaa in a text of nothing but a, you find three at each letter. That takes time, and no trick helps.</p>
<p><b>"He" is in "the" as well.</b> The search knows no words, only letters. If you want whole words, check whether there is a space before and after.</p>
<p><b>Memory.</b> With ten thousand words the map had $43{,}278$ places. If you keep a table with all letters for each of them, it gets large. Better remember only the ways that exist.</p>
<p><b>The same word twice in the list.</b> Then both end at the same place. Remember both, or throw one away before.</p>
<p>Alfred Aho and Margaret Corasick published it in 1975, to search through lists of books. In books the dashed arrows are called failure links.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(words) {
  put all words on the map, one place per beginning
  for each place u, those near the start first {
    v <- the place before u, c <- the letter between
    j <- jump[v]
    while j has no way with c and isn't the start
      j <- jump[j]
    jump[u] <- the place from j with c,
               or the start (none, or u itself)
    next_word[u] <- jump[u] if a word ends there,
                    else next_word[jump[u]]
  }
}

search(text) {
  v <- the start
  for each letter c of the text {
    while v has no way with c and isn't the start
      v <- jump[v]
    v <- the place from v with c, or the start
    report the word at v, then next_word[v], and so on
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in the words and the text. What was found is blue. The table shows where on the map you stand after each letter. Try the words a, ab, bab and bc with the text abccab. Where do you jump?</p>
'''
demo_js = ESC + r'''

function acRun() {
    const pats = document.getElementById('acpats').value.split(/[\s,]+/).filter(Boolean), text = document.getElementById('actext').value, out = document.getElementById('acout');
    if (!pats.length) { out.innerHTML = '<p>Type in a few words.</p>'; return; }
    const ac = new AhoCorasick(pats), trace = [], hits = ac.search(text, trace);
    const strOf = []; strOf[0] = '';
    const q = [0]; for (let i = 0; i < q.length; i++) for (const [c, u] of ac.next[q[i]]) { strOf[u] = strOf[q[i]] + c; q.push(u); }
    const cover = new Uint8Array(text.length);
    hits.forEach(([e, i]) => cover.fill(1, e - pats[i].length + 1, e + 1));
    const marked = Array.from(text).map((c, i) => cover[i] ? '<span style="color: blue; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('');
    let table = '';
    if (text.length <= 40) {
        table = '<table class="trace"><tr><th></th>' + Array.from(text).map((_, i) => '<td>' + (i + 1) + '</td>').join('') + '</tr><tr><th>letter</th>' + Array.from(text).map(c => '<td>' + escapeHtml(c) + '</td>').join('') +
            '</tr><tr><th>place</th>' + trace.map(v => '<td style="font-family: monospace;">' + (escapeHtml(strOf[v]) || '·') + '</td>').join('') + '</tr></table>';
    }
    out.innerHTML = '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p>' + table + '<p>' + 'The map has ' + ac.next.length + ' places, and ' + hits.length + (hits.length === 1 ? ' word was found' : ' words were found') + (hits.length ? ': ' : '') +
        hits.slice(0, 40).map(([e, i]) => escapeHtml(pats[i]) + ' from letter ' + (e - pats[i].length + 2)).join(', ') + (hits.length > 40 ? ', …' : '') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>words <input type="text" id="acpats" value="he she his hers" size="40" oninput="acRun()" /></label><br/>
  <label>text <input type="text" id="actext" value="ushers" size="40" oninput="acRun()" /></label>
  <div id="acout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360825.360855">Efficient String Matching: An Aid to Bibliographic Search</a> - Aho and Corasick (1975), the original paper.</li>',
 '<li><a rel="external" href="https://compiler.club/aho-corasick/">Aho-Corasick</a> - compiler.club, the post whose style this blog follows.</li>',
 '<li><a href="../kmp/index.html">Knuth-Morris-Pratt</a> - the single-pattern version of failure links.</li>',
]
page('aho-corasick/index.html', 'Aho-Corasick', body, 'cores/aho-corasick.js', demo_js, demo_html, 'acRun();', further)
