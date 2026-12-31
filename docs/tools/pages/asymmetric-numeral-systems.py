import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Write a $7$ after $123$, and you have $1237$. The number is ten times as large now, and you can read the last digit again whenever you want.</p>
<p>But suppose that nearly all your digits are zeros. Isn't it a waste that a $0$ takes as much room as a $7$? It would be better if a common digit made the number only a little larger, and a rare one a lot.</p>
<p>That is possible, and it is one of the best ways to make files smaller. Jarek Duda, a student in Kraków at that time, found it around 2009. Ten years later it was in Facebook's Zstandard, in Apple's phones and in the picture format JPEG XL.</p>
<p>I like it because it puts a whole message into one number, and nothing about it is harder than division with remainder.</p>

<h3 id="a-number-that-holds-the-message">Three of Four Numbers Are Blue</h3>
<p>Your message has only the letters $a$ and $b$, and $a$ comes three times as often. So colour all numbers. Three of every four are blue and belong to $a$. Every fourth one is red and belongs to $b$:</p>
<img src="img/slots.svg" alt="the numbers from 0 to 31; 3, 7, 11 and so on are red and belong to b, the others are blue and belong to a; from 5 the letter a leads to 6 and the letter b leads to 23"/>
<p>The whole message is one number $x$. To add a letter, go to the number in place $x$ of that colour, where you count from $0$.</p>
<p>Say you are at $5$. The blue numbers are $0, 1, 2, 4, 5, 6$, and place $5$ is the $6$. So an $a$ takes you from $5$ to $6$. The red ones are $3, 7, 11, 15, 19, 23$. So a $b$ takes you from $5$ to $23$.</p>
<p>Let us write $aaba$, beginning at $3$:</p>
<table class="steps">
<thead><tr><th>letter</th><th>from</th><th>to</th><th>times</th></tr></thead>
<tbody>
<tr><td>a</td><td>3</td><td>4</td><td>1.3</td></tr>
<tr><td>a</td><td>4</td><td>5</td><td>1.3</td></tr>
<tr><td>b</td><td>5</td><td>23</td><td class="result">4.6</td></tr>
<tr><td>a</td><td>23</td><td class="result">30</td><td>1.3</td></tr>
</tbody>
</table>
<p><b>A common letter costs little, and a rare one a lot.</b> There are so many blue numbers that the next one is never far away.</p>

<h3 id="reading-it-back">Reading It Back</h3>
<p>You get the number $30$. What was the message?</p>
<p>$30$ leaves the remainder $2$ when you divide by $4$. So it is blue, and the last letter was an $a$. Which place does it have among the blue ones? Before it are seven full groups of four with three blue numbers each, and then two more. That is $7 \cdot 3 + 2 = 23$. So before that $a$ you were at $23$.</p>
<p>$23$ leaves the remainder $3$, so it is red and that was a $b$. Before it are $5$ red ones, so you were at $5$. Go on like this until you are back at $3$.</p>
<p><b>You get the letters in reverse</b>, like plates from a pile. So whoever writes begins with the last letter. Then the reader gets the first one first.</p>

<h3 id="what-you-save">What You Save</h3>
<p>If you spend one bit on every letter, a million letters take $125{,}000$ bytes. With three blue numbers in four, an $a$ costs $0.415$ bits and a $b$ costs $2$. If $a$ really comes three times as often, the file has about $101{,}000$ bytes.</p>
<p><b>The more one letter dominates, the better it gets.</b> Suppose that $99$ of $100$ letters are an $a$. Then you colour $99$ of $100$ numbers blue, and the million letters fit into about $10{,}000$ bytes. <a href="../huffman-coding/index.html">Huffman's code</a> can't do that. It must spend at least one whole bit on each letter.</p>
<p>No method can do better than this. How much a letter must cost at least is what <a href="../entropy/index.html">entropy</a> tells you.</p>

<h3 id="keeping-the-state-small">When the Number Gets Too Large</h3>
<p>The number for a long text would have millions of digits. Nobody wants to calculate with that. So keep only the top part, and send off the rest as you go.</p>
<p><b>While you write</b>, keep $x$ below about two billion. If the next letter would make it too large, first write the lowest byte of $x$ into the file and drop it.</p>
<p><b>While you read</b>, do the opposite. When $x$ falls below about eight million, take a byte from the file and hang it on at the end.</p>
<p>Both sides follow the same rule. So the reader takes a byte at exactly the moments when the writer gave one away. All numbers fit into $32$ bits.</p>
<p><b>The groups are larger, too.</b> Real programs use groups of $4{,}096$ numbers instead of $4$. Then you can give each of $256$ possible bytes its fair share. The demo does it like that. On $99\%$ equal letters it needed $0.0822$ bits per letter, and the limit was $0.0821$.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Three methods do the same job:</p>
<ul>
<li><b><a href="../huffman-coding/index.html">Huffman's code</a></b> is simple and fast. It is fine if no letter is very common.</li>
<li><b><a href="../arithmetic-coding/index.html">Arithmetic coding</a></b> makes files just as small as this. It is slower, but it can easily change its mind about the letters after each one.</li>
<li><b>This method</b> makes the same small files and reads as fast as Huffman's code. For each letter you need one look into a table and one multiplication. So it is the best choice for files that are written once and read often.</li>
</ul>
<p><b>It doesn't find any patterns.</b> It only knows how often each letter comes. So real programs first replace what they have seen before, with something like <a href="../lz77-deflate/index.html">LZ77</a>, and use this for what is left.</p>
<p>In general, a group has $M$ numbers, and letter $s$ gets $f_s$ of them, beginning with number $c_s$. To write $s$, go from $x$ to $M \lfloor x / f_s \rfloor + (x \bmod f_s) + c_s$. That makes $x$ about $M / f_s$ times as large and costs $\log_2 (M / f_s)$ bits. The kind that calculates like this is called rANS. If you put all the steps into a table beforehand, it is called tANS, and that is what Zstandard does.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># f[s]: how many of M numbers belong to letter s
# c[s]: the first of them
write(text) {
  x <- 2^23
  for each letter s, from the last to the first {
    while x is too large for s:
      put the lowest byte of x into the file
      x <- x / 256, rounded down
    x <- M * (x / f[s], rounded down)
         + x mod f[s] + c[s]
  }
  put x into the file
}

read(file, n) {
  x <- the last number in the file
  repeat n times {
    r <- x mod M
    s <- the letter that r belongs to
    output s
    x <- f[s] * (x / M, rounded down) + r - c[s]
    while x &lt; 2^23:
      x <- 256 * x + the next byte, backwards
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text. The page counts the letters, puts the text into one number, reads it back, and compares the size with Huffman's code. The text to begin with has almost only $a$ in it, and there you see the largest difference.</p>
'''
demo_js = ESC + r'''

function anRun() {
    const txt = document.getElementById('anin').value, out = document.getElementById('anout');
    if (!txt.length || txt.length > 200000) { out.textContent = 'Type between 1 and 200,000 characters.'; return; }
    const chars = [...new Set(txt)], idx = new Map(chars.map((ch, i) => [ch, i])), xs = [...txt].map(ch => idx.get(ch));
    if (chars.length > M) { out.textContent = 'Too many different characters.'; return; }
    const counts = chars.map(() => 0); xs.forEach(i => counts[i]++);
    const model = quantise(counts), t0 = performance.now(), enc = ransEncode(xs, model), t1 = performance.now(), dec = ransDecode(enc, xs.length, model), t2 = performance.now();
    const okDec = dec.every((v, i) => v === xs[i]), n = xs.length, H = entropyBits(counts), hb = huffmanBits(counts);
    out.innerHTML = escapeHtml(n.toLocaleString('en-US') + ' characters, ' + chars.length + ' different. rANS: ' + enc.length.toLocaleString('en-US') + ' bytes, ' + (enc.length * 8 / n).toFixed(3) + ' bits per character (encoded in ' + (t1 - t0).toFixed(1) + ' ms, decoded in ' + (t2 - t1).toFixed(1) + ' ms, ' + (okDec ? 'decoded exactly' : 'decoding FAILED') + ').') + '<br/>' +
        escapeHtml('Entropy of the counts: ' + H.toFixed(3) + ' bits per character, ' + Math.ceil(H * n / 8).toLocaleString('en-US') + ' bytes; Huffman: ' + hb.toFixed(3) + ' bits per character. (The 4 bytes of the final state are included, which dominates short texts; the frequency table, which a real format would store, is not.)');
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="anin" rows="4" cols="60" oninput="anRun()">aaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaacaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</textarea>
  <p id="anout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://arxiv.org/abs/0902.0271">Asymmetric Numeral Systems</a> - Duda (2009), arXiv:0902.0271.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1311.2540">Asymmetric Numeral Systems: Entropy Coding Combining Speed of Huffman Coding with Compression Rate of Arithmetic Coding</a> - Duda (2013), arXiv:1311.2540.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8878">RFC 8878: Zstandard Compression and the application/zstd Media Type</a> - Collet and Kucherawy (2021): FSE, a tabled ANS.</li>',
]
page('asymmetric-numeral-systems/index.html', 'Asymmetric Numeral Systems', body, 'cores/asymmetric-numeral-systems.js', demo_js, demo_html, 'anRun();', further)
