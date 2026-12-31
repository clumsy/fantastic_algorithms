import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two children have each made a bracelet with letters on the beads. On the phone they want to find out whether they are the same. One reads BANANA, the other NANABA. Is it the same bracelet?</p>
<p>That is hard to say, because a bracelet has no beginning. Each of them began somewhere. You could turn one bracelet bead by bead and compare each time. With six beads that is quickly done. With a million it takes for ever.</p>
<p>It is better if they agree on where to begin. "Begin where the word comes first in the dictionary." Then both read the same word, and if they don't, the bracelets are different.</p>
<p>Chemists do this with atoms in a ring, and programs that compare the outlines of shapes do too.</p>
<p>I like it because you find this beginning in one go, without ever turning the bracelet.</p>

<h3 id="rotations">BANANA</h3>
<p>There are six places to begin. These are the words you get:</p>
<table class="steps words">
<thead><tr><th>begin at bead</th><th>word</th></tr></thead>
<tbody>
<tr><td>1</td><td>BANANA</td></tr>
<tr><td>2</td><td>ANANAB</td></tr>
<tr><td>3</td><td>NANABA</td></tr>
<tr><td>4</td><td>ANABAN</td></tr>
<tr><td>5</td><td>NABANA</td></tr>
<tr><td>6</td><td class="result">ABANAN</td></tr>
</tbody>
</table>
<p>In the dictionary ABANAN comes first. The word of the other child is in the list too, at bead $3$. So it is the same bracelet, and that child would also have found ABANAN.</p>
<p>But we don't want to write down all the words. With a million beads that would be a million words with a million letters each.</p>

<h3 id="one-candidate">One Favourite and Its Rivals</h3>
<p>Read the bracelet round twice, so BANANABANANA. Then every one of the six words stands in it somewhere in one piece. Go through it from left to right and remember the best beginning so far. Let us call it the favourite.</p>
<p>At first it is bead $1$, the B. Bead $2$ is an A, which is smaller, so that is the new favourite. Bead $3$ is an N and has no chance. Bead $4$ is an A again. Now there is a rival. It begins just as well as the favourite, and you can't decide yet.</p>
<p>You read on. The favourite goes A, N, A, N. The rival goes A, N, A, and then comes a B. <b>The B comes before the N, so the rival wins:</b></p>
<img src="img/switch.svg" alt="the letters BANANABANANA in a row; below, the favourite from bead 2 with A, N, A, N and the rival from bead 4 with A, N, A, B; the first three letters agree, and at the fourth the B beats the N"/>
<p>But at the same B another rival is still in the race, bead $6$. It has only an A so far, and now the B. The new favourite has an N there. So bead $6$ wins again, and it stays the favourite until the end:</p>
<table class="steps words">
<thead><tr><th>favourite</th><th>rival</th><th>the same</th><th>then</th><th>wins</th></tr></thead>
<tbody>
<tr><td>bead 1</td><td>bead 2</td><td></td><td>A before B</td><td>bead 2</td></tr>
<tr><td>bead 2</td><td>bead 4</td><td>ANA</td><td>B before N</td><td>bead 4</td></tr>
<tr><td>bead 4</td><td>bead 6</td><td>A</td><td>B before N</td><td class="result">bead 6</td></tr>
</tbody>
</table>

<h3 id="no-letter-twice">Why No Letter Is Read Twice</h3>
<p>If a rival drops out, you could begin again at the next bead. But then you would read many letters over and over.</p>
<p>You don't have to. The rival agreed with the favourite up to now. So what you have read is the beginning of the favourite, and you know that by heart. Whether another rival is hidden in it can be worked out once and for all. "If five letters agreed, the last two of them could be a new beginning."</p>
<p>That is the same trick as in the <a href="../kmp/index.html">search that never goes back</a>. There you look for a word in a text. Here the bracelet looks for itself.</p>
<p>So each bead is read twice at most, once in each round. For a million beads my computer needed $35$ thousandths of a second. It took no longer for the nasty bracelet ABABAB…, where almost every bead is a rival.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know about the bracelet:</p>
<ul>
<li><b>Are two bracelets the same, or do you want to sort many of them?</b> Find the beginning for each, and compare the words.</li>
<li><b>Memory is short.</b> Then <a href="../lyndon-factorization/index.html">cut the word into pieces that never get smaller</a>. That finds the same beginning and needs only three numbers.</li>
<li><b>Only once, and only two bracelets.</b> Then look for one word in the other one written twice. If you find it, they are the same.</li>
<li><b>How many different bracelets are there at all?</b> See <a href="../burnside/index.html">counting what is the same</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A bracelet can be turned over.</b> Then you read it backwards. If that counts as the same, find the beginning for both directions and take the smaller word.</p>
<p><b>Several beginnings are equally good.</b> In ABABAB there are three. That doesn't matter, because the word is the same.</p>
<p><b>Capital and small letters.</b> For a computer all capital letters come before the small ones. Make them all alike first.</p>
<p><b>One place too far.</b> Since you go round twice, the result can lie in the second round. Then take off the number of beads once.</p>
<p>Kellogg Booth published it in 1980. In books the word is called the lexicographically least rotation.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_beginning(s) {
  t <- s written twice
  best <- 0                # counting from 0
  rival[...] <- none    # how many letters a rival has
                           # in common, less one
  for each place j of t from 1 on {
    i <- rival[j - best - 1]
    while i isn't none and t[j] != t[best + i + 1] {
      if t[j] &lt; t[best + i + 1]
        best <- j - i - 1          # the rival wins
      i <- rival[i]           # the next shorter rival
    }
    if t[j] = t[best + i + 1]     # with none, i is -1
      rival[j - best] <- i + 1
    else {
      if t[j] &lt; t[best]: best <- j
      rival[j - best] <- none
    }
  }
  return best, less the length of s if it is too large
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in the letters of a bracelet. You see where to begin, and when the favourite changed. Then type in NANABA. Does the same word come out? As a check, the page also tries every beginning.</p>
'''
demo_js = ESC + r'''

function boothRun() {
    const s = document.getElementById('boothin').value, out = document.getElementById('boothout');
    if (!s) { out.innerHTML = '<p>Type in a few letters.</p>'; return; }
    const trace = [], k = boothRotation(s, trace), changes = [];
    let prev = 0;
    trace.forEach(({ j, k: kk }) => { if (kk !== prev) { changes.push('bead ' + (kk % s.length + 1) + ' at letter ' + (j + 1)); prev = kk; } });
    let best = s, bestK = 0;
    if (s.length <= 5000) for (let r = 1; r < s.length; r++) { const y = s.slice(r) + s.slice(0, r); if (y < best) { best = y; bestK = r; } }
    const rot = s.slice(k) + s.slice(0, k);
    out.innerHTML = '<p>Begin at bead ' + (k + 1) + ': <span style="font-family: monospace;"><span style="color: gray;">' + escapeHtml(s.slice(0, k)) + '</span>|<span style="color: blue;">' + escapeHtml(s.slice(k)) + '</span></span> → <b style="font-family: monospace;">' + escapeHtml(rot) + '</b></p>' +
        '<p>' + (changes.length ? 'The favourite changed to ' + changes.slice(0, 30).join(', to ') + (changes.length > 30 ? ', …' : '') : 'The first bead stayed the favourite all the time') + '.</p>' +
        (s.length <= 5000 ? '<p>Trying every beginning gives ' + (best === rot ? 'the same word' : '<b>another word, from bead ' + (bestK + 1) + '</b>') + '.</p>' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>beads <input type="text" id="boothin" value="BANANA" size="30" oninput="boothRun()" /></label>
  <div id="boothout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(80)90149-0">Lexicographically Least Circular Substrings</a> - Booth (1980), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(81)90013-4">Fast Canonization of Circular Strings</a> - Shiloach (1981), a comparison-based $O(n)$ algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(83)90017-2">Factorizing Words over an Ordered Alphabet</a> - Duval (1983), the Lyndon-factorization route to the same answer.</li>',
]
page('booth-rotation/index.html', "Booth's Least Rotation", body, 'cores/booth-rotation.js', demo_js, demo_html, 'boothRun();', further)
