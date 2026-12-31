import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You receive seven bits over a bad line, and one of them is wrong. Can you find out which one, without asking again? You can, if the sender has put in three extra bits at the right places. Then the message itself tells you the number of the wrong
bit.</p>
<p>The memory of every server does this all day long. Rays from space and a little heat turn a bit round now and then, and nobody notices, because the memory repairs it at once.</p>
<p>Richard Hamming invented it in the late 1940s at Bell Labs. He could use the computer only at weekends, and when a bit went wrong, it stopped and his weekend was lost.</p>
<p>I like it because the repair needs hardly any thought. You combine a few numbers, and the result is the place of the mistake.</p>

<h3 id="four-bits">Four Bits</h3>
<p>You want to send $1, 0, 1, 1$. Number seven places from $1$ to $7$. Leave $1, 2$ and $4$ free for now, and put your bits into $3, 5, 6$ and $7$:</p>
<table class="steps">
<tbody>
<tr><td>place</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
<tr><td>data</td><td></td><td></td><td>1</td><td></td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>sent</td><td class="result">0</td><td class="result">1</td><td>1</td><td class="result">0</td><td>0</td><td>1</td><td>1</td></tr>
</tbody>
</table>
<p><b>Combine the places of all the ones.</b> They are $3, 6$ and $7$. In binary that is $011, 110$ and $111$. In each column count the ones. If there is an odd number, write $1$, otherwise $0$. You get $010$, and that is $2$. This way of combining is called XOR.</p>
<p><b>Now make it zero.</b> Put a $1$ at place $2$. Then the $2$ is there twice and cancels out. The places $1$ and $4$ get a $0$. So you send $0110011$, and whoever combines the places of its ones gets $0$.</p>

<h3 id="parity-by-position">One Goes Wrong</h3>
<p>On the way place $5$ is turned round, and $0110111$ arrives. The ones are at $2, 3, 5, 6$ and $7$ now. Combine them:</p>
<img src="img/positions.svg" alt="Hamming(7,4) for the data 1 0 1 1: positions 1 to 7 with their binary numbers, parity at positions 1, 2 and 4, data at 3, 5, 6 and 7; the codeword 0 1 1 0 0 1 1 is sent, position 5 flips, and the XOR of the positions of the received 1 bits, 2, 3, 5, 6, 7, is 101 in binary, which is 5" style="display: block; width: 85%; margin: 2em auto;"/>
<p>It is $101$, and that is $5$. So place $5$ is wrong. Turn it round again, and the message is repaired.</p>
<p><b>Why does it work?</b> Before it was $0$. Only one place has come in or gone out, and combining anything with $0$ gives just that. So the result is always the place of the mistake, whichever it is. It also works if one of the three extra bits is wrong.</p>
<p><b>Why are the extra bits at $1, 2$ and $4$?</b> These numbers have a single one in binary. Each of them changes exactly one column. So with these three you can bring any result to $0$, whatever the data are.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>You can also draw three circles that overlap. That makes seven fields, one for each place. In every circle there must be an even number of ones:</p>
<img src="img/circles.svg" alt="three overlapping circles for checks 1, 2 and 4 with the received bits in their seven regions; position 5 holds the flipped bit; checks 1 and 4 count 3 ones and fail, check 2 counts 4 ones and passes, and the only region inside circles 1 and 4 but outside 2 is position 5" style="display: block; width: 75%; margin: 2em auto;"/>
<p>If a bit goes wrong, the count is wrong in just those circles where it lies. Here the circles $1$ and $4$ are wrong and $2$ is right. Only one field is in the first two and outside the third, and that is place $5$.</p>

<h3 id="how-much-does-it-cost">What Does It Cost?</h3>
<p>Three extra bits for four is a lot. But it gets better with longer messages:</p>
<table class="steps">
<thead><tr><th>extra</th><th>data</th><th>together</th></tr></thead>
<tbody>
<tr><td>3</td><td>4</td><td>7</td></tr>
<tr><td>4</td><td>11</td><td>15</td></tr>
<tr><td>7</td><td>120</td><td>127</td></tr>
<tr><td>10</td><td>1,013</td><td>1,023</td></tr>
</tbody>
</table>
<p>With seven extra bits there are $128$ possible results. One says that all is well, and each of the others names a place. So nothing is wasted, and no code that repairs one mistake can do with less.</p>
<p>In general $r$ extra bits protect $2^r - 1 - r$ bits.</p>

<h3 id="one-more-parity-bit">Two Mistakes</h3>
<p>If two bits go wrong, the result names a third place that is quite innocent. Then you make it worse.</p>
<p><b>Add one more bit</b> so that the whole message has an even number of ones. After one mistake the number is odd, and you repair it. After two it is even again, but the places don't give $0$. So you know that something is wrong, and you don't touch it.</p>
<p>Memory in servers does it like this, with $8$ extra bits for every $64$. One mistake is repaired. With two the computer stops, and that is better than going on with wrong numbers.</p>

<h3 id="distance">Why It Can't Be Fewer</h3>
<p>Count in how many places two words differ. This is called their distance. Any two words that Hamming allows differ in at least three places. If one bit goes wrong, the word is still nearer to the right one than to any other.</p>
<p>So the distance tells you what a code can do. With $3$ it repairs one mistake, with $4$ it also notices a second one, and with $5$ it repairs two.</p>
<p><b>Sending everything three times</b> also has the distance $3$. But then you need two extra bits for each one.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Mistakes often come together.</b> A scratch on a disc ruins thousands of bits in a row. Then one repair for each block isn't enough. Mix the blocks before you send them, so that the scratch hits each only once. Or take <a
href="../reed-solomon/index.html">Reed-Solomon Codes</a>, which repair whole bytes.</p>
<p><b>It doesn't protect you from people.</b> Whoever changes a message on purpose also computes new extra bits. Against that you need a <a href="../sha-256/index.html">hash</a> and a key.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># combine the places of all the ones
places(word) = XOR of all i with word[i] = 1

send(data, r) {
  word <- 2^r - 1 places, from 1 on
  put data where the place is no power of two
  s <- places(word)
  for j in 0 .. r - 1 {
    word[2^j] <- digit j of s
  }
  # now places(word) = 0
}

receive(word) {
  s <- places(word)
  if s != 0: turn word[s] round
  return the data
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the four bits, and place $5$ is wrong. Click on other bits to turn them round. What happens with two mistakes?</p>
'''
demo_js = ESC + r'''

let hmRx = [], hmCw = [], hmData = [], hmR = 3;
function hmEncode() {
    const bits = document.getElementById('hmdata').value.replace(/[^01]/g, '').split('').map(Number), out = document.getElementById('hmout');
    hmR = 2; while (hammingParams(hmR).k < bits.length) hmR++;
    if (!bits.length || hmR > 6) { out.textContent = 'Write 1 to 57 zeros and ones.'; return; }
    const k = hammingParams(hmR).k;
    hmData = bits.concat(new Array(k - bits.length).fill(0));
    hmCw = secdedEncode(hmData, hmR); hmRx = hmCw.slice(); hmDraw();
}
function hmFlip(i) { hmRx[i] ^= 1; hmDraw(); }
function hmDraw() {
    const n = hmCw.length - 1, cell = (b, i, row) => {
        const par = i === n ? 'overall' : ((i + 1) & i) === 0 ? 'parity' : 'data', changed = row === 'rx' && b !== hmCw[i];
        return '<span ' + (row === 'rx' ? 'onclick="hmFlip(' + i + ')" ' : '') + 'title="position ' + (i === n ? 'overall parity' : i + 1) + ', ' + par + '" style="display: inline-block; width: 1.4em; text-align: center; margin: 1px; border: 1px solid ' + (changed ? 'red' : par === 'data' ? 'var(--input-border)' : 'var(--blue)') + '; cursor: ' + (row === 'rx' ? 'pointer' : 'default') + '; color: ' + (changed ? 'red' : 'inherit') + '">' + b + '</span>';
    };
    const plain = hammingDecode(hmRx.slice(0, n)), ext = secdedDecode(hmRx), flips = hmRx.reduce((s, b, i) => s + (b !== hmCw[i]), 0);
    const okPlain = plain.data.join() === hmData.join();
    document.getElementById('hmfig').innerHTML = 'sent: ' + hmCw.map((b, i) => cell(b, i, 'cw')).join('') + '<br/>arrived: ' + hmRx.map((b, i) => cell(b, i, 'rx')).join('');
    document.getElementById('hmout').innerHTML = 'The blue boxes are the extra bits, and the last one counts all the ones. ' + flips + ' bit' + (flips === 1 ? ' is' : 's are') + ' wrong.<br/>' +
        'Plain decoder: syndrome ' + plain.syndrome.toString(2).padStart(hmR, '0') + ' = ' + plain.syndrome + (plain.syndrome ? ', so it flips position ' + plain.syndrome : ', so it changes nothing') + '; the data comes out ' + (okPlain ? '<b>right</b>' : '<b>wrong</b>') + '.<br/>' +
        'With the extra parity bit: ' + (ext.status === 'ok' ? 'no error seen' : ext.status === 'corrected' ? 'one error, corrected' : 'two errors detected; it refuses to guess') + (ext.data ? ', data ' + (ext.data.join() === hmData.join() ? 'right' : 'wrong') : '') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>data <input id="hmdata" size="20" value="1011"/></label>
  <button onClick="hmEncode()">Send</button>
  <p id="hmfig" style="font-family: 'Source Code Pro', Menlo, monospace;"></p>
  <p id="hmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1950.tb00463.x">Error Detecting and Error Correcting Codes</a> - Hamming (1950).</li>',
 '<li>The Theory of Error-Correcting Codes - MacWilliams and Sloane (1977), chapter 1, Hamming codes and the sphere-packing bound.</li>',
]
page('hamming-codes/index.html', 'Hamming Codes', body, 'cores/hamming-codes.js', demo_js, demo_html, 'hmEncode(); hmFlip(4);', further)
