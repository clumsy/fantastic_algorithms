import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Scratch a CD with a key, and it still plays. Tear a corner off a QR code, and your phone still reads it. Two disks in a computer die, and no file is lost. How can that be? What is gone is gone.</p>
<p>The trick is to send a little more than you need, and to choose it well. You could send everything twice. But then, if the two copies differ, you don't know which one is right. There is something much better.</p>
<p>Irving Reed and Gustave Solomon found it in 1960. The pictures of Jupiter and Saturn from the two Voyager probes came to us with it, over billions of kilometres and with a transmitter as weak as a light bulb.</p>
<p>I like it because the idea is a line on squared paper.</p>

<h3 id="four-points">Two Numbers, Four Points</h3>
<p>You want to send the numbers $3$ and $2$. Draw a line that begins at the height $3$ and climbs by $2$ in every step. Then send four points on it, the heights $3, 5, 7, 9$.</p>
<p>On the way one number is damaged. The other side gets $3, 5, 1, 9$. It knows that all four should lie on one line, and they don't. So it tries the lines through two points each and counts how many points lie on them:</p>
<table class="steps">
<thead><tr><th>through points</th><th>line</th><th>points on it</th></tr></thead>
<tbody>
<tr><td>1 and 2</td><td>3, 5, 7, 9</td><td class="result">3</td></tr>
<tr><td>1 and 3</td><td>3, 2, 1, 0</td><td>2</td></tr>
<tr><td>1 and 4</td><td>3, 5, 7, 9</td><td class="result">3</td></tr>
<tr><td>2 and 3</td><td>9, 5, 1, &minus;3</td><td>2</td></tr>
<tr><td>3 and 4</td><td>&minus;15, &minus;7, 1, 9</td><td>2</td></tr>
</tbody>
</table>
<p>Only one line has three points on it. So the third number was wrong, and it should be $7$. The message is $3$ and $2$.</p>
<p><b>Nobody had to say where the error was.</b> The line gave it away.</p>

<h3 id="how-many-errors">Lost or Wrong?</h3>
<p><b>If a number is lost</b> and you know which one, any two points are enough to draw the line again. So with four points you may lose two.</p>
<p><b>If a number is wrong</b> and you don't know which one, it is harder. With four points you can repair one. Two wrong points and one right one can also lie on a line, and then you couldn't tell.</p>
<p>So the rule is simple. <b>Each lost number costs one extra point, and each wrong one costs two.</b> For a wrong one you must find out the place and the value.</p>
<p><b>For longer messages take a curve.</b> A line is fixed by two numbers, a parabola by three, and with ten numbers you take a curve that is fixed by ten. If you send $16$ points of it, you can repair three wrong ones or lose six.</p>

<h3 id="bytes-as-a-field">Why Not With Normal Numbers?</h3>
<p>With normal numbers the heights would soon be huge, or they would have decimals that get rounded. A byte has only $256$ values. So you need a way of calculating in which adding, multiplying and dividing always gives a byte again.</p>
<p>There is one. To add two bytes, compare them bit by bit, as in <a href="../chacha20/index.html">XOR</a>. For multiplying there is a table. Everything that you know about lines and curves is still true, and nothing is ever rounded.</p>
<p>Such a small world of numbers is called a finite field. This one has $256$ members.</p>
<p><b>Bytes are good against scratches.</b> A scratch destroys fifty bits in a row, but these are only seven or eight bytes. And a byte with eight wrong bits counts as one error. The bits of <a href="../hamming-codes/index.html">Hamming codes</a> would be lost here.</p>

<h3 id="decoding">Finding the Errors Quickly</h3>
<p>To try all lines works for four points. For $255$ bytes there are far too many curves. So the real method is cleverer. It has four steps:</p>
<ol>
<li><b>The message stays as it is.</b> A few check bytes come after it. They are chosen so that the whole block gives $0$ at certain agreed places of the curve.</li>
<li><b>The reader works out the block at these places.</b> If all are $0$, nothing is wrong. If not, what comes out depends only on the errors and not on the message. It is like a fingerprint of the damage.</li>
<li><b>From the fingerprint you get the places.</b> A method called <a href="../berlekamp-massey/index.html">Berlekamp-Massey</a> finds the shortest rule behind these numbers, and the rule says where the errors are.</li>
<li><b>Then the values</b>, with one small formula for each error.</li>
</ol>
<img src="img/block.svg" alt="the twelve letters of Reed-Solomon as bytes with ten check bytes in blue; five bytes are changed on the way, in red; from the fingerprint the decoder finds the places 0, 5, 11, 18 and 21 and puts them right"/>
<p>Ten check bytes can repair five errors, wherever they are, even in the check bytes themselves.</p>

<h3 id="erasures">Dead Disks</h3>
<p>If a disk dies, you know which one. So it counts as lost and not as wrong. With two extra disks any two may die, and you can work out everything that was on them. The same goes for a letter in the middle of a QR code, where a firm has put its logo.</p>
<p>Large storage centres do this all the time. With ten disks of data and four extra ones, any four may fail. To keep the same safety with copies, you would need five of everything.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Too many errors.</b> Usually the reader notices. But now and then the damaged block lies closer to another valid one, and he "repairs" it into something wrong. In our test that happened $95$ times out of $1{,}500$. So add a small checksum on top.</p>
<p><b>At most $255$ bytes in a block.</b> For more, cut the message into blocks, and mix their bytes. Then a long scratch hurts every block a little and none of them badly.</p>
<p><b>How much extra?</b> A QR code has four levels. The weakest repairs about $7\%$ of it and the strongest about $30\%$.</p>
<p><b>For very noisy lines</b>, where you know how sure you are of each bit, there are newer codes that come closer to what is possible. Your phone uses those on the air. For disks, tapes and printed codes this one is still the best.</p>
<p>In the same way you can share a secret among several people, so that any three of them can open it. That is <a href="../shamir-secret-sharing/index.html">Shamir's secret sharing</a>, and it is the same line.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># all numbers are bytes, + is XOR
write(message, extra) {
  g <- (x - 1) * (x - 2) * (x - 4) * ...,
       one factor for each extra byte
  r <- message * x^extra, remainder by g
  return message, r
}

read(block, extra) {
  for each agreed place p in 1, 2, 4, ...:
    print[p] <- the block as a curve, at p
  if all are 0: return the message
  rule   <- berlekamp_massey(print)
  places <- the zeros of rule
  if there are too few zeros: say it's broken
  for each place: work out its error, correct it
  look at the prints again: all must be 0 now
  return the message
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write a short text and choose how many extra bytes it gets, in blue. Click on a byte to damage it, or to lose it. Watch the reader put it right, and then damage one more than it can take.</p>
'''
demo_js = ESC + r'''

let rsCw = [], rsRx = [], rsNsym = 8, rsK = 0, rsErased = new Set(), rsMode = 'corrupt';
function rsEncodeText() {
    const msg = Array.from(new TextEncoder().encode(document.getElementById('rstext').value)), out = document.getElementById('rsout');
    rsNsym = 2 * Math.max(1, Math.min(32, Math.floor(+document.getElementById('rsn').value / 2) || 1));
    if (!msg.length || msg.length + rsNsym > 255) { out.textContent = 'Write 1 to ' + (255 - rsNsym) + ' letters.'; return; }
    rsK = msg.length; rsCw = rsEncode(msg, rsNsym); rsRx = rsCw.slice(); rsErased = new Set(); rsDraw();
}
function rsSetMode(m) { rsMode = m; document.getElementById('rsmode').textContent = m === 'corrupt' ? 'click a byte to damage it' : 'click a byte to lose it'; }
function rsClick(i) {
    if (rsMode === 'corrupt') { rsRx[i] = (rsRx[i] + 1 + Math.floor(Math.random() * 255)) & 255; rsErased.delete(i); }
    else { if (rsErased.has(i)) rsErased.delete(i); else rsErased.add(i); }
    rsDraw();
}
function rsRandom() { const t = rsNsym / 2; const where = new Set(); while (where.size < t) where.add(Math.floor(Math.random() * rsCw.length)); rsRx = rsCw.slice(); rsErased = new Set(); where.forEach(p => { rsRx[p] ^= 1 + Math.floor(Math.random() * 255); }); rsDraw(); }
function rsDraw() {
    const box = (v, i) => {
        const wrong = rsRx[i] !== rsCw[i] && !rsErased.has(i), er = rsErased.has(i), chk = i >= rsK;
        return '<span onclick="rsClick(' + i + ')" title="byte ' + i + (chk ? ', check byte' : '') + '" style="display: inline-block; width: 1.6em; text-align: center; margin: 1px; cursor: pointer; border: 1px solid ' + (wrong ? 'red' : er ? 'orange' : chk ? 'var(--blue)' : 'var(--input-border)') + '; color: ' + (wrong ? 'red' : er ? 'orange' : 'inherit') + '">' + (er ? '??' : v.toString(16).padStart(2, '0')) + '</span>';
    };
    document.getElementById('rsfig').innerHTML = rsRx.map(box).join('');
    const nErr = rsRx.reduce((s, v, i) => s + (v !== rsCw[i] && !rsErased.has(i) ? 1 : 0), 0), nEr = rsErased.size, out = document.getElementById('rsout');
    let res;
    if (nEr && !nErr) {
        const f = rsFillErasures(rsRx, rsNsym, [...rsErased]);
        res = f ? 'Filled in ' + nEr + ' erasure' + (nEr === 1 ? '' : 's') + ' from the syndromes: <b>' + escapeHtml(new TextDecoder().decode(new Uint8Array(f.slice(0, rsK)))) + '</b>' + (f.join() === rsCw.join() ? ', exactly the block that was sent.' : '.') : 'More erasures than check bytes: cannot fill them in.';
    } else if (nEr) res = 'This demo handles either errors or erasures in one block; clear one kind to decode.';
    else {
        const d = rsDecode(rsRx, rsNsym);
        res = d.ok ? (d.errors.length ? 'Found ' + d.errors.length + ' error' + (d.errors.length === 1 ? '' : 's') + ' at byte' + (d.errors.length === 1 ? ' ' : 's ') + d.errors.join(', ') + ' and fixed ' + (d.errors.length === 1 ? 'it' : 'them') + ': ' : 'No errors: ') + '<b>' + escapeHtml(new TextDecoder().decode(new Uint8Array(d.msg))) + '</b>' + (d.msg.join() !== rsCw.slice(0, rsK).join() ? ' (this is WRONG: with so many errors the block looks like a different message)' : '') : 'Broken. There are more than ' + rsNsym / 2 + ' errors.';
    }
    out.innerHTML = rsK + ' bytes of text and ' + rsNsym + ' extra ones (blue). That is enough for ' + rsNsym / 2 + ' wrong bytes or ' + rsNsym + ' lost ones. Now ' + nErr + (nErr === 1 ? ' is' : ' are') + ' wrong and ' + nEr + (nEr === 1 ? ' is' : ' are') + ' lost.<br/>' + res;
}
'''
demo_html = r'''
<div id="demo">
  <label>text <input id="rstext" size="30" value="Hello, Reed-Solomon!"/></label>
  <label>extra bytes <input id="rsn" size="3" value="8"/></label>
  <button onClick="rsEncodeText()">Write</button><br/>
  <button onClick="rsSetMode('corrupt')">Damage bytes</button>
  <button onClick="rsSetMode('erase')">Lose bytes</button>
  <button onClick="rsRandom()">As much random damage as it can take</button>
  <span id="rsmode" style="font-size: 0.8em; color: var(--muted);">click a byte to damage it</span>
  <p id="rsfig" style="font-family: 'Source Code Pro', Menlo, monospace; font-size: 0.85em;"></p>
  <p id="rsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0108018">Polynomial Codes over Certain Finite Fields</a> - Reed and Solomon (1960).</li>',
 '<li>Algebraic Coding Theory - Berlekamp (1968), the decoding algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1964.1053699">Cyclic Decoding Procedures for Bose-Chaudhuri-Hocquenghem Codes</a> - Chien (1964), the search for the error positions.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1965.1053825">On Decoding BCH Codes</a> - Forney (1965), the error values.</li>',
]
page('reed-solomon/index.html', 'Reed-Solomon Codes', body, 'cores/reed-solomon.js', demo_js, demo_html, 'rsEncodeText(); rsRandom();', further)
