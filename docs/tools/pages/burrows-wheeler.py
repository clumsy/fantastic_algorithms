import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>If you shuffle the letters of a book, the book is lost. Nobody can put it together again. But there is one way of shuffling that you can undo, with nothing in your hand but the shuffled letters.</p>
<p>And it does something useful. Afterwards equal letters stand side by side, many times in a row. Then you can write "forty times e" and not forty letters. So the text gets short.</p>
<p>That is how the program bzip2 packs files. And in the laboratory you search for a piece of DNA in this way, among three thousand million letters, in a thousandth of a second.</p>
<p>I like it because it looks like chaos, and yet nothing has been lost.</p>

<h3 id="sorted-rotations">Ananas</h3>
<p>We take the word ananas, which is what most of Europe calls a pineapple. Put a sign at the end that comes before all letters, for example $\$$. Now move the first letter to the end, again and again. That gives seven rows. Then sort them as in a dictionary:</p>
<img src="img/rotations.svg" alt="the seven sorted rows of ananas with a dollar sign at the end; the last letters of the rows, read from top to bottom, are s, dollar, n, n, a, a, a and stand on a blue ground"/>
<p><b>Write down only the last letters, from top to bottom.</b> That is s\$nnaaa. The two n stand side by side, and the three a as well.</p>
<p>Why is that? In each row the last letter is the one that stood <em>before</em> the first in the word. The rows that begin with "an" come one after the other. And before "an" there is often an n. In a long English text you find a thousand rows that begin with "he ". Before them there is nearly always a t.</p>

<h3 id="undoing-it">The Way Back</h3>
<p>All you have now is s\$nnaaa. How do you get ananas out of it?</p>
<p>You know the first letters too, because they are the same ones in order. So \$aaanns. Write both next to each other, and number the letters that occur several times from top to bottom:</p>
<table class="steps">
<thead><tr><th>row</th><th>first</th><th>last</th></tr></thead>
<tbody>
<tr><td>1</td><td>$</td><td>s</td></tr>
<tr><td>2</td><td>a₁</td><td>$</td></tr>
<tr><td>3</td><td>a₂</td><td>n₁</td></tr>
<tr><td>4</td><td>a₃</td><td>n₂</td></tr>
<tr><td>5</td><td>n₁</td><td>a₁</td></tr>
<tr><td>6</td><td>n₂</td><td>a₂</td></tr>
<tr><td>7</td><td>s</td><td>a₃</td></tr>
</tbody>
</table>
<p>In every row the last letter stands in the word just before the first. Begin in row $1$. Before the end of the word there is an s. Where does an s come first? In row $7$. Before it stands a₃. That is in row $4$, and before it n₂. Then come row $6$ with a₂, row $3$ with n₁ and row $5$ with a₁. In row $2$ you have reached the $\$$, and you are done.</p>
<p>You have read s, a, n, a, n, a. Backwards that is ananas.</p>
<p>But why is the third a on the right the same as the third a on the left? The rows that begin with an a are sorted by what comes after it. And the rows that <em>end</em> with an a are sorted by what they begin with, and that is just what comes after this a. So both times they are in the same order.</p>

<h3 id="why-it-helps-compression">How It Gets Short</h3>
<p>After the shuffling nothing is shorter yet. Now each letter is replaced by a number. How many other letters have been used since this one last came? If a letter comes twice in a row, the number is $0$. From many equal letters you get many zeros, and you can <a href="../huffman-coding/index.html">write those down very briefly</a>.</p>
<p>I took the first sentence of a novel by Dickens, forty times in a row. How often does a new letter begin?</p>
<table class="steps">
<thead><tr><th></th><th>changes of letter</th></tr></thead>
<tbody>
<tr><td>the text as it is</td><td>4,160</td></tr>
<tr><td>after the shuffling</td><td class="result">56</td></tr>
</tbody>
</table>
<p>And of the numbers, $99$ in a hundred are zero.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the text is for:</p>
<ul>
<li><b>It should become as small as possible, and there is time.</b> Take this, with a good code after it.</li>
<li><b>It must be quick to pack and very quick to unpack.</b> Then <a href="../lz77-deflate/index.html">point back to what was there before</a>. Zip does that.</li>
<li><b>You want to search in it too.</b> The shuffled letters are enough for that, and they take less room than the text. Only a few counts have to be added.</li>
<li><b>You only want to search, and memory doesn't matter.</b> See <a href="../suffix-array/index.html">all endings in order</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't write down all the rows.</b> For a book that would be a million rows with a million letters each. It is enough to sort the endings, and there are quick ways to do that.</p>
<p><b>Don't forget the sign at the end.</b> Without it you get all the letters in the right order, but in a ring. You don't know where the word begins.</p>
<p><b>Short texts gain nothing.</b> The equal letters only come together if the same words come again and again. bzip2 always takes $900{,}000$ letters at once.</p>
<p><b>Pictures and packed files gain nothing either.</b> There is hardly anything in them that repeats.</p>
<p>Michael Burrows and David Wheeler published it in 1994. Wheeler had thought of it ten years before and not told many people about it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shuffle(text) {
  t <- text + "$"
  sort all endings of t
  for each ending, in this order
    write down the letter just before it
}                    # before the whole text comes "$"

undo(last) {
  first <- the letters of last, sorted
  partner[i] <- the row where the same letter
                last[i] comes first (3rd a to 3rd a)
  row <- the row that begins with "$"
  text <- ""
  repeat until last[row] is "$" {
    text <- last[row] + text
    row <- partner[row]
  }
  return text
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in a word and look at the last letters of the rows. The more often the same comes again, the fewer changes there are. Then take the sentence by Dickens. Which letters stand side by side, and why?</p>
'''
demo_js = ESC + r'''

function bwRun() {
    const s = document.getElementById('bwin').value.replace(/\u0000/g, ''), out = document.getElementById('bwout');
    const L = bwt(s), back = inverseBwt(L), m = moveToFront(L), z = m.filter(x => x === 0).length;
    const show = x => escapeHtml(x.replace(/\u0000/g, '$').replace(/ /g, '␣'));
    let html = '<p style="font-family: monospace; word-break: break-all;">' + show(L) + '</p><p>' + 'These are ' + (s.length + 1) + ' signs. A new letter began ' + runs(s + '\u0000') + ' times before, and now <b>' + runs(L) + '</b> times. Of the numbers, ' + (m.length ? (100 * z / m.length).toFixed(0) : 0) + ' percent are zero. The way back ' + (back === s ? 'gives the text again.' : '<b>gives something else!</b>') + '</p>';
    if (s.length && s.length <= 16) {
        const t = s + '\u0000', rot = Array.from(t, (_, i) => t.slice(i) + t.slice(0, i)).sort();
        html += '<table class="bits">' + rot.map(r => '<tr>' + [...r].map((c, i) => '<td' + (i === 0 ? ' style="color: blue;"' : i === r.length - 1 ? ' style="color: darkorange;"' : '') + '>' + show(c) + '</td>').join('') + '</tr>').join('') + '</table>';
    }
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>text <input type="text" id="bwin" value="ananas" size="50" oninput="bwRun()" /></label>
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
