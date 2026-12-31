import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A machine reports every second whether all is well. It is, $95$ times out of $100$. You were expecting that, so there is almost nothing to tell. But you can't send less than one bit. Or can you? You can, if you turn the whole message into one single
number.</p>
<p>This is how your phone stores videos, and how 7-Zip makes files smaller than other programs. The idea is from about 1960, and in the 1970s Jorma Rissanen and Richard Pasco found a way to compute it.</p>
<p>I like it because it divides the work so neatly. One part is a few lines that never change. The other part has to guess what comes next, and there you can be as clever as you like.</p>

<h3 id="a-message-is-an-interval">Three Letters in Two Digits</h3>
<p>Your messages have only the letters $a$, $b$ and $c$. The $a$ comes in $60\%$ of the cases, the $b$ in $30\%$ and the $c$ in $10\%$. You want to send "bac".</p>
<p>Take the line from $0$ to $1$ and give each letter a piece of it, as long as the letter is likely. $a$ gets $0$ to $0.6$, $b$ gets $0.6$ to $0.9$, and $c$ the rest. For the first letter go to its piece. Divide this piece in the same way, and go on with the next letter:</p>
<table class="steps">
<thead><tr><th>letter</th><th>from</th><th>to</th></tr></thead>
<tbody>
<tr><td></td><td>0</td><td>1</td></tr>
<tr><td>b</td><td>0.6</td><td>0.9</td></tr>
<tr><td>a</td><td>0.6</td><td>0.78</td></tr>
<tr><td>c</td><td class="result">0.762</td><td class="result">0.78</td></tr>
</tbody>
</table>
<img src="img/intervals.svg" alt="three rows of nested intervals: [0, 1) split into a, b, c with b chosen, giving [0.6, 0.9); that split again with a chosen, giving [0.6, 0.78); that split with c chosen, giving [0.762, 0.78), width 0.018, which the 7-bit binary fraction 0.1100010 identifies" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>Now send any number from the last piece.</b> $0.77$ will do. So you send $77$, and that is the whole message.</p>

<h3 id="and-back">And Back Again</h3>
<p>Your friend gets the $0.77$ and knows the three pieces. It lies in the piece of $b$, so the first letter is $b$. Then he stretches this piece to the whole line and looks where the number is now:</p>
<table class="steps">
<thead><tr><th>number</th><th>letter</th><th>stretched</th></tr></thead>
<tbody>
<tr><td>0.77</td><td>b</td><td>(0.77 − 0.6) / 0.3</td></tr>
<tr><td>0.567</td><td>a</td><td>0.567 / 0.6</td></tr>
<tr><td>0.944</td><td>c</td><td></td></tr>
</tbody>
</table>
<p>He must also know when to stop. So send the length as well, or keep a small piece for "the end".</p>

<h3 id="what-it-costs">What Does It Cost?</h3>
<p>The last piece is $0.3 \cdot 0.6 \cdot 0.1 = 0.018$ long. The longer a piece is, the fewer digits you need to name a number in it. A likely letter hardly makes it shorter, so it costs next to nothing. A rare one makes it much shorter and costs a lot.</p>
<p>In bits a letter with the probability $p$ costs $\log_2(1/p)$. For the $a$ that is $0.74$ and for the $c$ it is $3.3$. This is exactly the <a href="../entropy/index.html">entropy</a>, and nobody can do better. At the end you pay up to two bits more, for the whole
message.</p>
<p><b>It pays for long messages.</b> For "bac" it takes $7$ bits, and <a href="../huffman-coding/index.html">Huffman Coding</a> would take $5$. But for $100{,}000$ reports of the machine it takes $28{,}900$ bits. Huffman needs at least one for each, so $100{,}000$.</p>

<h3 id="finite-precision">With 32 Bits</h3>
<p>After a hundred letters the piece is so short that no computer can write down its ends. So you have to send digits before you are finished.</p>
<p><b>Send what is certain.</b> If the piece lies between $0.762$ and $0.78$, every number in it begins with $7$. Send the $7$ and forget it. Then the piece is $0.62$ to $0.8$, and there is room again. A computer does this in binary. If the piece lies in the lower half, it sends a $0$, and
in the upper half a $1$. Then it doubles the piece.</p>
<p><b>There is one nasty case.</b> The piece gets shorter and shorter, but it lies across the middle, for example from $0.49$ to $0.51$. No digit is certain. Then the computer stretches the middle and remembers that it owes a bit. As soon as it is clear on which side the number
is, it sends that bit, and all the ones that it owes, turned round.</p>
<p><b>Both sides must round in the same way.</b> So use whole numbers and no decimals. A single difference in the last place, and everything after it is garbage.</p>

<h3 id="models">Who Says How Likely a Letter Is?</h3>
<p>You can count the letters first and send the table along. But there is something better.</p>
<p><b>Learn on the way.</b> Give every letter the count $1$. After each one, add something to its count and divide the line anew. Your friend sees the same letters in the same order, so he has the same counts. You never have to send them.</p>
<p>To find the piece of a letter you have to add up all the counts before it. A <a href="../fenwick-tree/index.html">Fenwick Tree</a> does that in a few steps. Peter Fenwick invented it for exactly this.</p>
<p><b>Look at what came before.</b> After a "q" the "u" is nearly certain. Keep separate counts for each letter before, and the "u" costs almost nothing. The better you guess, the shorter it gets. A large language model with this at its end is the best program
for squeezing text that there is, and one of the slowest.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Nothing may have the probability $0$.</b> If a letter has no piece and it comes all the same, you are stuck.</p>
<p><b>One wrong bit ruins the rest.</b> With Huffman coding you often find your way back after a few letters. Here everything depends on everything before.</p>
<p><b>It isn't the fastest.</b> It multiplies for every letter. <a href="../asymmetric-numeral-systems/index.html">Asymmetric Numeral Systems</a> squeeze just as well and are much quicker to unpack. So newer programs use those.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># the piece of a letter: from lo to hi, out of total
encode(lo, hi, total) {
  size <- high - low + 1
  high <- low + size * hi / total - 1
  low  <- low + size * lo / total
  repeat {
    if high &lt; half: send 0 and what you owe as 1s
    else if low >= half {
      send 1 and what you owe as 0s
      take half away from both
    }
    else if both are in the middle half {
      owe one more
      take a quarter away from both
    }
    else stop
    low  <- 2 * low
    high <- 2 * high + 1
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Squeeze a text of your own, and see whether it comes back. The program learns the letters on the way. Below are the reports of the machine, and you can change how often all is well.</p>
'''
demo_js = ESC + r'''

function acRun() {
    const s = document.getElementById('actext').value, out = document.getElementById('acout');
    if (!s.length) { out.textContent = 'Enter some text.'; return; }
    const bytes = utf8Bytes(s), t0 = performance.now(), bits = acEncode(bytes, adaptiveModel(256)), back = utf8String(acDecode(bits, bytes.length, adaptiveModel(256))), ms = performance.now() - t0;
    const counts = new Array(256).fill(0); bytes.forEach(b => counts[b]++);
    const N = bytes.length, H = counts.reduce((a, c) => c ? a - c / N * Math.log2(c / N) : a, 0);
    const huff = huffmanBits(counts);
    const hex = []; for (let i = 0; i < Math.min(bits.length, 256); i += 4) hex.push(parseInt(bits.slice(i, i + 4).join('').padEnd(4, '0'), 2).toString(16));
    out.innerHTML = N + ' bytes → <b>' + bits.length + ' bits</b> (' + (bits.length / N).toFixed(3) + ' for each, ' + (100 * bits.length / (8 * N)).toFixed(1) + '% of what it was). It came back ' + (back === s ? 'exactly' : 'WRONG') + '.<br/>' +
        'For comparison: the byte entropy is ' + H.toFixed(3) + ' bits per byte, so ' + Math.ceil(H * N) + ' bits with the counts known in advance, and a Huffman code built from those counts takes ' + huff + ' bits plus its table. The adaptive model sends no table but starts with all 256 byte values equally likely, so it pays ' + Math.max(0, bits.length - Math.ceil(H * N)) + ' bits to learn the counts; that cost is fixed, so it matters less the longer the text.<br/>' +
        '<span style="font-family: monospace; font-size: 0.8em; word-break: break-all;">' + hex.join('') + (bits.length > 256 ? '…' : '') + '</span>';
}
function huffmanBits(counts) {
    let nodes = counts.filter(c => c > 0);
    if (nodes.length === 1) return nodes[0];
    let total = 0; nodes.sort((a, b) => a - b);
    while (nodes.length > 1) { const a = nodes.shift(), b = nodes.shift(), m = a + b; total += m; let i = 0; while (i < nodes.length && nodes[i] < m) i++; nodes.splice(i, 0, m); }
    return total;
}
function acCoin() {
    const p = +document.getElementById('acp').value, out = document.getElementById('accout');
    if (!(p > 0 && p < 1)) { out.textContent = 'Use 0 < p < 1.'; return; }
    const N = 20000, coin = []; for (let i = 0; i < N; i++) coin.push(Math.random() < p ? 0 : 1);
    const ones = coin.reduce((a, b) => a + b, 0), bits = acEncode(coin, adaptiveModel(2)).length, q = ones / N, H = q > 0 && q < 1 ? -(q * Math.log2(q) + (1 - q) * Math.log2(1 - q)) : 0;
    const back = acDecode(acEncode(coin, adaptiveModel(2)), N, adaptiveModel(2)).join() === coin.join();
    out.textContent = N.toLocaleString('en-US') + ' reports, ' + ones + ' of them bad, take ' + bits.toLocaleString('en-US') + ' bits. That is ' + (bits / N).toFixed(4) + ' for each. The entropy is ' + H.toFixed(4) + ', and Huffman would need 1. They came back ' + (back ? 'exactly' : 'WRONG') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="actext" rows="4" cols="60">It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness.</textarea><br/>
  <button onClick="acRun()">Squeeze it</button>
  <p id="acout"></p>
  <label>all is well <input id="acp" size="5" value="0.95"/></label>
  <button onClick="acCoin()">Send the reports</button>
  <p id="accout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/214762.214771">Arithmetic Coding for Data Compression</a> - Witten, Neal and Cleary (1987), the integer coder with pending bits.</li>',
 '<li><a rel="external" href="https://doi.org/10.1147/rd.203.0198">Generalized Kraft Inequality and Arithmetic Coding</a> - Rissanen (1976), finite-precision arithmetic coding.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/spe.4380240306">A New Data Structure for Cumulative Frequency Tables</a> - Fenwick (1994), the tree, written for adaptive arithmetic coding.</li>',
]
page('arithmetic-coding/index.html', 'Arithmetic Coding', body, 'cores/arithmetic-coding.js', demo_js, demo_html, 'acRun(); acCoin();', further)
