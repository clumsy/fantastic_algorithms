import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In front of you is a door with a keypad. The code has four digits. The door doesn't wait for you to press "enter". It opens as soon as the last four digits you pressed are the right ones.</p>
<p>If you try all $10{,}000$ codes one after the other, you press $40{,}000$ keys. But the end of one code can be the beginning of the next. If you press 1, 2, 3, 4 and then 5, you have tried two codes, 1234 and 2345. So how few keys are enough for all codes?</p>
<p>The answer is $10{,}003$. Shorter is impossible, because each key can complete one code at most.</p>
<p>Nobody needs that for doors. But robots find out in this way where they are on a printed strip, and the letters of DNA are read in short pieces and put together like that.</p>
<p>I like it because it sounds like a puzzle that takes a lot of patience, and then you just go for a walk.</p>

<h3 id="the-de-bruijn-graph">Two Buttons, Three Digits</h3>
<p>Take a door with only two buttons, $0$ and $1$, and a code with three digits. There are eight codes. One after the other that would be $24$ keys. With this row it is ten:</p>
<table class="steps">
<thead><tr><th>keys</th><th>0</th><th>0</th><th>0</th><th>1</th><th>0</th><th>1</th><th>1</th><th>1</th><th>0</th><th>0</th></tr></thead>
<tbody>
<tr><td>code</td><td></td><td></td><td class="result">000</td><td class="result">001</td><td class="result">010</td><td class="result">101</td><td class="result">011</td><td class="result">111</td><td class="result">110</td><td class="result">100</td></tr>
</tbody>
</table>
<p>From the third key on, every key completes a new code, and none comes twice. How do you find such a row?</p>
<p><b>Only the last two digits matter for what comes next.</b> So draw four rooms, one for each pair of digits. If you are in room $01$ and press $0$, the last two are now $10$, so you walk over into that room. On the way you have completed the code $010$. Each code is a corridor:</p>
<img src="img/graph.svg" alt="four rooms 00, 01, 10 and 11 with eight corridors, one for each code of three digits; 000 leads from room 00 back to itself, 001 from 00 to 01, and so on"/>
<p>So you need a walk that goes along every corridor exactly once. That is an <a href="../eulerian-tour/index.html">old question</a>, and the answer is easy. It works if as many corridors lead into each room as out of it. Here it is two each time, because you can press $0$ or $1$, and because a $0$ or a $1$ can have dropped out at the front.</p>

<h3 id="lyndon-words">Without a Map</h3>
<p>For long codes the map gets large. There is a way to write down the row directly, and it is almost a miracle.</p>
<p>Take all words of zeros and ones whose length divides $3$, so with one digit or three. Keep only those that come first in the dictionary among all their <a href="../booth-rotation/index.html">rotations</a>. $001$ stays, but $010$ and $100$ go, because they are the same turned round. Four words are left. Put them in order, and write them one after the other:</p>
<table class="steps">
<thead><tr><th>words</th><th>0</th><th>001</th><th>011</th><th>1</th></tr></thead>
<tbody>
<tr><td>together</td><td colspan="4" class="result">00010111</td></tr>
</tbody>
</table>
<p>That is exactly the row from above, without the last two keys. They are only the beginning once more. It works for any number of buttons and any length. For the door with four digits it begins $0000100020003$ and so on.</p>

<h3 id="indexing-a-bit">Where Am I?</h3>
<p>Turn it round now. Somebody shows you three digits of the row. Then you know at once where in the row they are, because each piece comes only once. That is what the printed strip for the robot does.</p>
<p>Chess programs use it inside a single number. A number has $32$ bits, and you want to know where the last $1$ is. You multiply by a certain row with $32$ bits, and the five bits at the front tell you the place. No loop is needed.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are two ways to such a row, and they are good for different things:</p>
<ul>
<li><b>You want any row, or many different ones.</b> Walk through the rooms. At each junction you may choose.</li>
<li><b>You want it quickly and with little memory.</b> Write down the words in order. That gives the smallest row of all.</li>
<li><b>All codes, but each only one step away from the one before.</b> That is something else. See <a href="../gray-code/index.html">switching one lamp at a time</a>.</li>
<li><b>Certain pieces are given, and you look for a text that contains them.</b> The same map helps. But with real DNA some pieces are missing and some are wrong, and that makes it hard.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A ring or a line?</b> As a ring, eight digits are enough. If you press them one after the other, the first two have to come again at the end.</p>
<p><b>It grows fast.</b> With ten digits and a code of length eight you have a row of a hundred million keys.</p>
<p><b>Good doors don't open like that.</b> They want an "enter", or they lock after three wrong codes. Then the row is of no use, and that is a good thing.</p>
<p>Camille Flye Sainte-Marie counted these rows in 1894. They are named after Nicolaas de Bruijn, who did it again in 1946 and only heard about it later.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>row_with_all_words(k, n) {       # k buttons, length n
  a[0 .. n] <- all 0
  row <- empty
  go(t, p) {
    if t > n {
      if p divides n: write a[1 .. p] into the row
      return
    }
    a[t] <- a[t - p]             # repeat what was
    go(t + 1, p)
    for j = a[t - p] + 1 .. k - 1 {
      a[t] <- j               # or begin something new
      go(t + 1, t)
    }
  }
  go(1, 1)
  return row
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose the buttons and how long the code is. You get the row with all codes in it, and you see where your own code comes. Then type in the ten digits and a length of $4$. How late does your PIN come?</p>
'''
demo_js = ESC + r'''

function dbRun() {
    const out = document.getElementById('dbout'), alpha = [...new Set([...document.getElementById('dba').value.replace(/\s/g, '')])], n = Math.floor(+document.getElementById('dbn').value);
    const k = alpha.length;
    if (k < 1 || !(n >= 1)) { out.textContent = 'There has to be at least one button, and the code needs at least one digit.'; return; }
    if (k ** n > 200000) { out.textContent = 'That would be ' + (k ** n).toLocaleString('en-US') + ' codes. This page can take 200,000.'; return; }
    const seq = deBruijn(k, n), str = seq.map(i => alpha[i]).join(''), straight = str + str.slice(0, n - 1);
    const word = document.getElementById('dbw').value.replace(/\s/g, '');
    let find = '';
    if (word) {
        if (word.length !== n || [...word].some(c => !alpha.includes(c))) find = '<p>"' + escapeHtml(word) + '" is no code with ' + n + ' of these buttons.</p>';
        else { const at = straight.indexOf(word); find = '<p>"' + escapeHtml(word) + '" is complete after ' + (at + n).toLocaleString('en-US') + ' keys.</p>'; }
    }
    const shown = straight.length > 3000 ? straight.slice(0, 3000) + '…' : straight;
    const at = word && word.length === n ? straight.indexOf(word) : -1;
    const html = at >= 0 && at + n <= 3000 ? escapeHtml(shown.slice(0, at)) + '<mark>' + escapeHtml(shown.slice(at, at + n)) + '</mark>' + escapeHtml(shown.slice(at + n)) : escapeHtml(shown);
    out.innerHTML = '<p>' + 'There are ' + seq.length.toLocaleString('en-US') + ' codes, and ' + straight.length.toLocaleString('en-US') + ' keys are enough for all of them.</p>' + find +
        '<p style="font-family: monospace; word-break: break-all; line-height: 1.4;">' + html + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>buttons <input id="dba" size="12" value="01"/></label>
  <label>length <input id="dbn" size="3" value="3"/></label>
  <label>your code <input id="dbw" size="8" value="110"/></label>
  <button onClick="dbRun()">Write it out</button>
  <div id="dbout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0012-365X(78)90002-X">Necklaces of Beads in k Colors and k-ary de Bruijn Sequences</a> - Fredricksen and Maiorana (1978).</li>',
 '<li>A Combinatorial Problem - de Bruijn (1946), Proceedings of the Koninklijke Nederlandse Akademie van Wetenschappen 49.</li>',
 '<li>Using de Bruijn Sequences to Index a 1 in a Computer Word - Leiserson, Prokop and Randall (1998), MIT technical report.</li>',
]
page('de-bruijn/index.html', 'De Bruijn Sequences', body, 'cores/de-bruijn.js', demo_js, demo_html, 'dbRun();', further)
