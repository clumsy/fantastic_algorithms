import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Is "ok" somewhere in "book"? And "bk"? With such a short word you see it. But if somebody gives you a text of a million letters and asks a thousand such questions, you don't want to read all of it each time.</p>
<p>You could write down all pieces of the text in advance. But there are 500 thousand million of them. No disk is large enough for that.</p>
<p>So build <b>a house with few rooms</b>. Each door has a letter on it. You begin at the entrance and go through the doors, letter by letter. If you get through, the piece is in the text. If at some point there is no such door, it isn't.</p>
<p>And that needs only 1.6 million rooms, for all the 500 thousand million pieces. It works because many pieces may share a room.</p>
<p>With it you can also count how often a piece comes up, and find what two texts have in common.</p>
<p>I like it because the house grows with the text. If a letter is added, you build one room, or at most two.</p>

<h3 id="end-positions">All Pieces of "book"</h3>
<p>There are nine different ones: b, o, k, bo, oo, ok, boo, ook and book. Ask of each one <b>after which letter it ends</b>. The o ends after the second letter and also after the third, for it comes up twice:</p>
<table class="steps words">
<thead><tr><th>ends after letter</th><th>these pieces</th></tr></thead>
<tbody>
<tr><td>1</td><td>b</td></tr>
<tr><td>2</td><td>bo</td></tr>
<tr><td class="result">2 and 3</td><td class="result">o</td></tr>
<tr><td>3</td><td>boo, oo</td></tr>
<tr><td>4</td><td>book, ook, ok, k</td></tr>
</tbody>
</table>
<p>Pieces that end in the same places go on in the same way. After "oo" and after "boo" there can only come a k. So one room is enough for both. That makes five rooms and the entrance:</p>
<img src="img/house.svg" alt="six rooms: the entrance, b, bo, o, boo with oo, and book with ook, ok and k; eight arrows with letters lead from one to the next, and the way through o, o and k is orange"/>
<p>Now look for "ook". Go through o, through o and through k, and you are there. It is in the text. And "bk"? After the b there is only a door with o. So it isn't.</p>

<h3 id="how-often">How Often?</h3>
<p>That is easy too. In the room of o it says "2 and 3". So the o comes up twice.</p>
<p>But you needn't write down all these places. In a long text that would be far too many. A number for each room is enough. And you get it from the longer pieces: wherever "boo" ends, an o ends too.</p>
<p>So each room has a sign: "If you cut off more at the front, you end up there." From "boo, oo" the sign leads to o. In the end each room passes its number on to where its sign points, beginning with the longest.</p>

<h3 id="adding-a-character">Building It Letter by Letter</h3>
<p>You don't need to know the whole word in advance. Each letter brings one new room, for the whole word so far:</p>
<table class="steps words">
<thead><tr><th>letter</th><th>rooms</th></tr></thead>
<tbody>
<tr><td>b</td><td>(b)</td></tr>
<tr><td>o</td><td>(b) (bo, o)</td></tr>
<tr><td>o</td><td>(b) (bo) <b>(o)</b> (boo, oo)</td></tr>
<tr><td>k</td><td>(b) (bo) (o) (boo, oo) (book, ook, ok, k)</td></tr>
</tbody>
</table>
<p>After two letters bo and o live together, for both end after the second letter. Then comes another o. Now <b>o ends in two places and bo in only one</b>. So they can't stay together, and o moves out.</p>
<p>That is the only thing that can happen. With each letter there is one new room, and at most one more by moving out. So with a million letters there are never more than two million rooms.</p>
<p>And how do you find the place? Go along the signs, from the last room on, and put in the new door everywhere until you come to a room that has it already. There you check whether somebody has to move out.</p>

<h3 id="two-texts">What Do Two Texts Have in Common?</h3>
<p>Take the house of "book" and go through it with "cooking". For the c there is no door. Then o, o and k work, and you have "ook". For the i there is no door again. So <b>ook</b> is the longest piece that both have.</p>
<p>If you are stuck somewhere, you needn't begin again. Follow the sign to a shorter piece and try there. So you read the second text only once.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is how often you ask, and whether the text still grows:</p>
<ul>
<li><b>Many questions about pieces of a text, or the text still grows.</b> Take this.</li>
<li><b>A very long text that stays as it is.</b> Then a <a href="../suffix-array/index.html">sorted list of all endings</a> needs much less room.</li>
<li><b>You want to see where something repeats, as a picture.</b> Then a <a href="../ukkonen/index.html">tree of all endings</a> is better.</li>
<li><b>One word in a text, only once.</b> Then just <a href="../kmp/index.html">read it once</a>.</li>
<li><b>Many words in a text.</b> Then build <a href="../aho-corasick/index.html">a map of the words</a>, not of the text.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Whoever moves out takes copies of all doors along.</b> The new room of o leads to the same rooms as the old one, and has the same sign.</p>
<p><b>Then change the signs.</b> The one of the old room and the one of the newest room both lead to the new one.</p>
<p><b>Count only at the end.</b> While you are building, the numbers aren't right yet. A room that comes from moving out begins with 0.</p>
<p><b>Doors take up space.</b> A table with 26 letters for each room is quick but large. If most doors are missing, a small list is better.</p>
<p>Anselm Blumer and others described it in 1985. In books it is called a suffix automaton. The rooms are states, and the signs are suffix links.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add_letter(c) {
  new <- a room for the whole word so far
  p <- the room that was the last one
  while p exists and has no door c {
    p.door[c] <- new
    p <- p.sign
  }
  if p does not exist: new.sign <- the entrance
  else {
    q <- p.door[c]
    if q.longest = p.longest + 1: new.sign <- q
    else {                        # somebody moves out
      r <- a copy of q, with longest = p.longest + 1
      while p exists and p.door[c] = q {
        p.door[c] <- r
        p <- p.sign
      }
      q.sign <- r;  new.sign <- r
    }
  }
}

is_in_text(piece) {
  room <- the entrance
  for c in piece {
    if room has no door c: return no
    room <- room.door[c]
  }
  return yes
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the house for "book", as a table. Look for "oo" and for "bk". Then type in a longer word, letter by letter, and watch how the rooms come. Does the number of rooms ever get larger than twice the number of letters?</p>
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
    for (let v = 0; v < Math.min(n, 40); v++) rows.push('<tr><td>' + v + '</td><td style="font-family: monospace;">' + (v ? escapeHtml(longest[v] || '…') : 'entrance') + '</td><td>' + (v ? (saA.len[saA.link[v]] + 1 === saA.len[v] ? '' : (saA.len[saA.link[v]] + 1) + ' to ') + saA.len[v] : '0') + '</td><td>' + (v ? saA.link[v] : '–') + '</td><td>' + (v ? saA.cnt[v] : '') + '</td></tr>');
    document.getElementById('saout').innerHTML = '<p>' + saS.length.toLocaleString() + (saS.length === 1 ? ' letter' : ' letters') + ' with ' + distinctSubstrings(saA).toLocaleString() + ' different pieces. The house has <b>' + n.toLocaleString() + (n === 1 ? ' room' : ' rooms') + '</b> and ' + transitionCount(saA).toLocaleString() + ' doors.' + (saS.length > 2 ? ' With so many letters there are never more than ' + (2 * saS.length - 1) + ' rooms and ' + (3 * saS.length - 4) + ' doors.' : '') + '</p>' +
        (saS.length <= 30 ? '<table class="trace"><tr><th>room</th><th>longest piece</th><th>how long</th><th>sign to</th><th>how often</th></tr>' + rows.join('') + '</table>' : '');
    saQuery();
}
function saQuery() {
    const p = document.getElementById('sap').value, t = document.getElementById('sat').value;
    const lcs = longestCommonSubstring(saA, t);
    document.getElementById('saq').textContent = '“' + p + '” ' + (occurrences(saA, p) ? 'comes up ' + (occurrences(saA, p) === 1 ? 'once' : occurrences(saA, p) + ' times') : 'isn’t in the text') + '. ' + (lcs ? 'The longest piece that is also in the second text is “' + lcs + '”.' : 'The second text has nothing in common with it.');
}
function saGrowth() {
    growthChart(document.getElementById('sagrowth'), { sizes: [300, 1000, 3000],
        make: n => Array.from({ length: n }, () => 'acgt'[Math.floor(Math.random() * 4)]).join(''),
        methods: [{ name: 'the house', run: s => distinctSubstrings(suffixAutomaton(s)), order: n => n },
                  { name: 'write down every piece', run: s => { const set = new Set(); for (let i = 0; i < s.length; i++) for (let j = i + 1; j <= s.length; j++) set.add(s.slice(i, j)); return set.size; }, order: n => n * n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>text <input type="text" id="sas" value="book" size="30" oninput="saBuild()" /></label><br/>
  <label>look for <input type="text" id="sap" value="oo" size="10" oninput="saQuery()" /></label>
  <label>second text <input type="text" id="sat" value="cooking" size="18" oninput="saQuery()" /></label>
  <div id="saout"></div>
  <p id="saq"></p>
  <p>How many different pieces are there in a random text of the letters a, c, g and t? Once the house counts them, and once every piece is written down.</p>
  <div id="sagrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0304-3975(85)90157-4">The Smallest Automaton Recognizing the Subwords of a Text</a> - Blumer, Blumer, Haussler, Ehrenfeucht, Chen and Seiferas (1985).</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/string/suffix-automaton.html">Suffix Automaton</a> - cp-algorithms, with proofs of the bounds and many applications.</li>',
 '<li><a href="../suffix-array/index.html">Suffix Arrays and LCP</a> - the other classic index of all substrings.</li>',
 '<li><a href="../aho-corasick/index.html">Aho-Corasick</a> - failure links that play the role of suffix links for many patterns.</li>',
]
page('suffix-automaton/index.html', 'Suffix Automata', body, 'cores/suffix-automaton.js', demo_js, demo_html, 'saBuild(); saGrowth();', further)
