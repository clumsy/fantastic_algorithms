import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Has this paragraph been copied from somewhere? To find out, you would have to compare it with every place in every other text, letter by letter. That takes long.</p>
<p>It would be better to have <b>one number for each piece of text</b>. Two numbers can be compared at once. If they are different, the pieces are different too, and you needn't read a single letter.</p>
<p>But where do you get all these numbers from? If you calculate each of them from the start, nothing is gained. The trick is that you move on by just one letter each time. Then hardly anything changes, and from the old number you get the new one with a tiny calculation.</p>
<p>That is how programs look for copied homework. And if you store a large file again, a similar trick finds the parts that have stayed the same.</p>
<p>I like it because it turns reading into arithmetic.</p>

<h3 id="adding-digits">Where Is 314?</h3>
<p>Let us look for 314 in the digits 1432718314. As a number for each piece we take something very simple, the <b>sum of its digits</b>. For 314 that is 8. Now go through all the pieces with three digits:</p>
<table class="steps">
<tbody>
<tr><td>piece</td><td>143</td><td>432</td><td>327</td><td>271</td><td>718</td><td>183</td><td>831</td><td>314</td></tr>
<tr><td>sum</td><td class="result">8</td><td>9</td><td>12</td><td>10</td><td>16</td><td>12</td><td>12</td><td class="result">8</td></tr>
</tbody>
</table>
<p>You don't have to add up three digits each time. From 143 to 432 the 1 goes out at the front, and a 2 comes in at the back. So $8 - 1 + 2 = 9$. That is always the same amount of work, even for pieces with a thousand digits.</p>
<p>Twice there is an 8. The last one is right. The first is a <b>false alarm</b>, because 143 has the same digits, only in another order. So whenever the number fits, you look at the digits themselves. All the others you never have to look at.</p>

<h3 id="a-rolling-hash">A Better Number</h3>
<p>With the sum there are too many false alarms. It would be better if the order mattered. So take the piece as the number it is, three hundred and fourteen, but keep only what is left when you divide it by 7. For 314 that is 6:</p>
<table class="steps">
<tbody>
<tr><td>piece</td><td>143</td><td>432</td><td>327</td><td>271</td><td>718</td><td>183</td><td>831</td><td>314</td></tr>
<tr><td>left over</td><td>3</td><td>5</td><td>5</td><td>5</td><td>4</td><td>1</td><td>5</td><td class="result">6</td></tr>
</tbody>
</table>
<p>This time there is only one 6. And you can get it from the one before as well. From 831 to 314:</p>
<ul>
<li>831 has 5 left over. The 8 in front is worth 800, and that has 2 left over. Take it away, and 3 is left.</li>
<li>Everything moves one place to the left, so times ten. That makes 30.</li>
<li>The 4 comes in at the back. 34, and divided by 7 that leaves 6.</li>
</ul>
<img src="img/windows.svg" alt="the digits 1432718314 with a frame that moves from 831 to 314; the 8 leaves at the front and is orange, the 4 comes in at the back and is blue"/>
<p>For letters it is the same. In a computer each letter is a number anyway.</p>

<h3 id="choosing-the-base">How Often Is There a False Alarm?</h3>
<p>If you divide by 7, there are only seven different results. So one piece in seven fits by chance. That is far too many for a long text. So you divide by a very large number, for example $2{,}147{,}483{,}647$. Then a false alarm hardly ever happens. In a million letters the demo hasn't found a single one.</p>
<p>And instead of times ten, multiply by a number that you have drawn at random. Then nobody can choose a text on purpose that causes false alarms all the time.</p>
<p>How much better that is you see from the simple sum. In a text with twenty thousand letters it had nearly two thousand false alarms.</p>

<h3 id="beyond-one-pattern">What Else You Can Do with It</h3>
<p>The number of a piece has nothing to do with what you are looking for. That makes more possible:</p>
<ul>
<li><b>Look for many words at once.</b> If all have the same length, put their numbers into a list. For each piece of the text look once whether its number is in it.</li>
<li><b>Does a text contain the same thing twice?</b> Put the number of every piece into a list. If one comes again, you have found it.</li>
<li><b>What is the longest passage that two texts share?</b> Try a length. If something is found, try a longer one, and otherwise a shorter one.</li>
</ul>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you are looking for:</p>
<ul>
<li><b>Many pieces of the same length, or repeats.</b> Take this.</li>
<li><b>One single word.</b> Use the search your programming language has. If you write it yourself, <a href="../kmp/index.html">KMP</a> needs no luck.</li>
<li><b>Many words of different lengths.</b> For that there is a <a href="../aho-corasick/index.html">machine for all words</a>.</li>
<li><b>Texts that are only similar.</b> See <a href="../minhash/index.html">short signatures</a>.</li>
<li><b>You will search the same text again and again.</b> Then prepare it once with a <a href="../suffix-array/index.html">sorted list of all endings</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>When you take something away, it may get negative.</b> Add the number you divide by once more. In many programming languages the rest would otherwise be negative too.</p>
<p><b>Large numbers in between.</b> Two numbers with ten digits multiplied have twenty. In some languages that doesn't fit, and then the result is wrong without a warning.</p>
<p><b>Always check.</b> Equal numbers are only a hint. If you leave the check out, you may be wrong once in a very long while.</p>
<p><b>Which digit goes out?</b> It is the first of the old piece, and it is worth the most. This is where most mistakes are made.</p>
<p>Richard Karp and Michael Rabin published it in 1987. In books such a number is called a rolling hash.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find(word, text) {          # q large, b at random
  m <- length of word
  top <- b^(m - 1), rest by q
  w <- number of word
  h <- number of the first m letters of text
  for i = 0, 1, 2, ... to the last piece {
    if h = w and the letters are really the same
      say "found at i"
    # move on by one letter
    h <- h - text[i] * top
    h <- h * b + text[i + m]
    h <- the rest of h divided by q
  }
}

number(piece) {
  h <- 0
  for each letter c: h <- rest of h * b + c by q
  return h
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Look for 314, and then for something in a text of your own. Below it says how often the numbers agreed, and how often that was a false alarm. Then switch to the simple sum. What happens in a long text?</p>
'''
demo_js = ESC + r'''

function rkRun() {
    const text = document.getElementById('rktext').value, pat = document.getElementById('rkpat').value;
    const weak = document.getElementById('rkweak').checked, st = { checks: 0, collisions: 0 };
    const hits = rabinKarp(text, pat, weak ? 1 : undefined, st);
    const cover = new Uint8Array(text.length); hits.forEach(h => cover.fill(1, h, h + pat.length));
    const marked = text.length <= 3000 ? Array.from(text).map((c, i) => cover[i] ? '<span style="color: darkorange; font-weight: bold;">' + escapeHtml(c) + '</span>' : escapeHtml(c)).join('') : '(long text)';
    let rep = '';
    for (let L = Math.min(40, text.length); L >= 2; L--) { const p = repeatedSubstring(text, L); if (p >= 0) { rep = '"' + escapeHtml(text.substr(p, L)) + '", with ' + L + ' letters'; break; } }
    document.getElementById('rkout').innerHTML = '<p style="font-family: monospace; word-break: break-all;">' + marked + '</p><p>' + (hits.length ? 'Found ' + (hits.length === 1 ? 'once' : hits.length + ' times') + ', beginning at letter ' + hits.slice(0, 20).map(h => h + 1).join(', ') + (hits.length > 20 ? ' and so on' : '') : 'Not found') +
        '. The numbers agreed ' + (st.checks === 1 ? 'once' : st.checks + ' times') + ', and ' + (st.collisions === 0 ? 'there was no false alarm.' : st.collisions + (st.collisions === 1 ? ' of these was a false alarm.' : ' of these were false alarms.')) + (rep ? ' The longest piece that comes twice is ' + rep + '.' : '') + '</p>';
}
function rkRandom() {
    document.getElementById('rktext').value = Array.from({ length: 2000 }, () => 'abcd'[Math.floor(Math.random() * 4)]).join('');
    document.getElementById('rkpat').value = 'abcda';
    rkRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>look for <input type="text" id="rkpat" value="314" size="12" oninput="rkRun()" /></label>
  <label><input type="checkbox" id="rkweak" onchange="rkRun()" /> only add up</label>
  <button onClick="rkRandom()">A long text</button><br/>
  <textarea id="rktext" rows="3" cols="50" style="max-width: 100%;" aria-label="the text" oninput="rkRun()">1432718314</textarea>
  <div id="rkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1147/rd.312.0249">Efficient Randomized Pattern-Matching Algorithms</a> - Karp and Rabin (1987), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rabin%E2%80%93Karp_algorithm">Rabin-Karp algorithm</a> - Wikipedia, including multiple-pattern search.</li>',
]
page('rabin-karp/index.html', 'Rabin-Karp', body, 'cores/rabin-karp.js', demo_js, demo_html, 'rkRun();', further)
