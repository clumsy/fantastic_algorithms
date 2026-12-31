import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A song book prints the chorus only once. After the second verse it just says "chorus", and everybody knows where to look.</p>
<p>A zip file does the same with anything you put into it. Whatever has come before is replaced by a short note, which says how far back it is and how long. Texts repeat words, web pages repeat commands, and pictures repeat colours. So most files become much smaller.</p>
<p>Jacob Ziv and Abraham Lempel had the idea in 1977. Phil Katz built it into PKZIP in 1993, and his format is still everywhere. It is in every zip file, in PNG pictures, and in nearly every web page that you open.</p>
<p>I like it because to unpack a file you need only two commands. Write this letter. Copy from there.</p>

<h3 id="copies-from-the-past">Abracadabra</h3>
<p>Take the text <em>abracadabra, abracadabra!</em> with its $25$ characters. Go from left to right. At each place ask whether you have seen the next few letters before:</p>
<table class="steps">
<thead><tr><th>note</th><th>you get</th></tr></thead>
<tbody>
<tr><td>a, b, r, a, c, a, d</td><td>abracad</td></tr>
<tr><td class="result">copy 4 from 7 back</td><td>abra</td></tr>
<tr><td>comma, space</td><td>,</td></tr>
<tr><td class="result">copy 11 from 13 back</td><td>abracadabra</td></tr>
<tr><td>!</td><td>!</td></tr>
</tbody>
</table>
<img src="img/tokens.svg" alt="two texts with one box for each letter; in abracadabra, abracadabra! two red pieces are copies, with arrows to where they come from; in baaaaaaaa! one red piece copies from one letter back"/>
<p>$25$ letters have become $12$ notes. In a longer text the notes get rarer and the copies longer.</p>
<p><b>A copy may even overlap itself.</b> Look at the second line. After <em>ba</em> comes "copy $7$ from $1$ back". Copy the $a$. Now there is one more $a$, so copy that, and so on. With one note you get as many as you like.</p>
<p><b>Short copies don't pay.</b> The note itself takes room. So only pieces of at least three letters are copied.</p>

<h3 id="finding-copies">Finding the Longest Copy</h3>
<p>Unpacking is easy, because the notes say where to look. Packing is the hard part. Where in the last $32{,}000$ letters does the longest matching piece begin?</p>
<p><b>Keep a list for every three letters.</b> Where did <em>abr</em> come before? At places $1$ and $8$. So look only there, the newest first, and see which goes on for longest. After $128$ tries stop looking, even if there are more.</p>
<p><b>Wait for one letter.</b> Sometimes it is better to write one more letter and begin the copy after it, because a longer one starts there. Most programs check that.</p>
<p>That is all that "fast" and "best" mean in a zip program. They only say how long it may look. A file that was packed slowly unpacks just as quickly.</p>

<h3 id="the-deflate-format">Short Notes for Common Things</h3>
<p>Now there is a list of letters and copies. Some come often, such as the letter $e$ or "copy $3$", and others hardly ever. So give the common ones short codes and the rare ones long codes. This is <a href="../huffman-coding/index.html">Huffman's method</a>.</p>
<p>Of course the other side must know the codes. They are sent along, and there is a nice trick for that. You only send how <em>long</em> each code is. Say $a$ has $1$ bit, $b$ has $2$, and $c$ and $d$ have $3$. Then count upwards:</p>
<table class="steps">
<thead><tr><th>letter</th><th>length</th><th>code</th></tr></thead>
<tbody>
<tr><td>a</td><td>1</td><td>0</td></tr>
<tr><td>b</td><td>2</td><td>10</td></tr>
<tr><td>c</td><td>3</td><td>110</td></tr>
<tr><td>d</td><td>3</td><td>111</td></tr>
</tbody>
</table>
<p>The lengths alone say everything. Both parts together are called DEFLATE.</p>
<p>How much does it save? We packed $20{,}000$ common English words. From $77{,}639$ bytes only $20{,}443$ were left. A usual zip program gets the same size to within half a percent, and each could unpack what the other had packed.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Many newer methods do the same with better parts:</p>
<ul>
<li><b>Everybody must be able to open it.</b> Take zip or gzip.</li>
<li><b>Your own data, and speed matters.</b> Take Zstandard. It looks further back, uses <a href="../asymmetric-numeral-systems/index.html">better codes</a>, and is faster.</li>
<li><b>Web pages.</b> Take Brotli. It knows the usual words before it begins.</li>
<li><b>As small as possible, and you have time.</b> Take xz. It looks back many megabytes.</li>
<li><b>Photos, music and films.</b> Don't pack them. They have been packed already, in a better way.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Zip a zip file, and it doesn't get smaller.</b> The repeats are gone, and what is left looks like chance.</p>
<p><b>Pack first, then lock.</b> A locked file looks like chance, too. If you do it the other way round, you save nothing.</p>
<p><b>A tiny file can become huge.</b> With "copy from $1$ back" a few kilobytes turn into gigabytes. People have sent such files to break programs. So set a limit when you unpack something from a stranger.</p>
<p><b>Size can give away a secret.</b> If a secret and something that a stranger chooses are packed together, the result gets shorter when both agree. In this way passwords were once stolen from web pages.</p>
<p>In books the letters are called literals, and the method is LZ77. The part of the past that it can see is the sliding window.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>pack(text) {
  i <- 0
  while i &lt; length of text {
    find the longest earlier piece that matches
      text from i on, by the list of places
      for its first 3 letters
    if it has at least 3 letters,
       and no longer one begins at i + 1 {
      output copy(length, how far back)
      i <- i + length
    } else {
      output text[i]
      i <- i + 1
    }
  }
}

unpack(notes) {
  for each note {
    if it is a letter: append it
    if it is copy(length, back):
      repeat length times:
        append the letter that is back places
        before the end
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text and pack it. You see how many letters and how many copies there are, and how many bytes are left. Below is the whole list of notes. Then type something without any repeats and compare.</p>
'''
demo_js = ESC + r'''

function lzRun() {
    const s = document.getElementById('lztext').value, out = document.getElementById('lzout'), tokOut = document.getElementById('lztok');
    const data = bytesOf(s), t0 = performance.now(), r = deflate(data), back = inflate(r.bytes), ms = performance.now() - t0;
    const lits = r.tokens.filter(t => typeof t === 'number').length, copies = r.tokens.length - lits, copied = data.length - lits;
    out.innerHTML = data.length + ' bytes became ' + r.tokens.length + ' notes, ' + lits + ' letters and ' + copies + ' copies that stand for ' + copied + ' bytes. With short codes that makes <b>' + r.bytes.length + ' bytes</b>' + (r.stored ? ' (it did not get smaller, so it was left as it is)' : '') + ', or ' + (data.length ? (100 * r.bytes.length / data.length).toFixed(1) : '0') + '%. Unpacked, the text comes back ' + (new TextDecoder().decode(new Uint8Array(back)) === s ? 'exactly' : 'WRONGLY') + ' (' + ms.toFixed(1) + ' ms).';
    let html = '', shown = 0;
    for (const t of r.tokens) {
        if (shown++ > 400) { html += '…'; break; }
        if (typeof t === 'number') html += escapeHtml(t === 10 ? '↵' : String.fromCharCode(t));
        else html += '<span style="color: var(--link); font-size: 0.8em;">(' + t[0] + ',' + t[1] + ')</span>';
    }
    tokOut.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="lztext" rows="5" cols="60">Peter Piper picked a peck of pickled peppers. A peck of pickled peppers Peter Piper picked. If Peter Piper picked a peck of pickled peppers, where's the peck of pickled peppers Peter Piper picked?</textarea><br/>
  <button onClick="lzRun()">Pack and unpack</button>
  <p id="lzout"></p>
  <p id="lztok" style="font-family: 'Source Code Pro', Menlo, monospace; font-size: 0.8em; word-break: break-all;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1977.1055714">A Universal Algorithm for Sequential Data Compression</a> - Ziv and Lempel (1977), LZ77.</li>',
 '<li><a rel="external" href="https://www.rfc-editor.org/rfc/rfc1951">RFC 1951: DEFLATE Compressed Data Format Specification version 1.3</a> - Deutsch (1996).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/79147.79150">A Fast Algorithm for Optimal Length-Limited Huffman Codes</a> - Larmore and Hirschberg (1990), package-merge.</li>',
]
page('lz77-deflate/index.html', 'LZ77 and DEFLATE', body, 'cores/lz77-deflate.js', demo_js, demo_html, 'lzRun();', further)
