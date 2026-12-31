import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Imagine a phone book that tells you everybody's number and doesn't contain a single name. If you know the name, you get the number. If somebody finds the book in the street, they don't even learn who is in it.</p>
<p>It is also much smaller than a normal phone book, because names take up most of the room. A computer that knows millions of names likes that.</p>
<p>There is a price. If you ask for somebody who isn't in it, you usually hear "I don't know". But now and then you get a wrong number.</p>
<p>That is a good deal wherever something is looked up again and again. For which word does what stand in a language model? On which disk does this file lie?</p>
<p>I like it because the number stands in no single place. It only appears when you add up three.</p>

<h3 id="three-cells">Four People, Nine Boxes</h3>
<p>In an office work Ann, Bob, Cy and Di. Each has a room from $0$ to $9$. We have nine boxes with one digit in each. From every name we work out three boxes by <a href="../sha-256/index.html">hashing</a>, and the same name always gives the same boxes:</p>
<table class="steps">
<thead><tr><th>name</th><th>room</th><th>boxes</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>6</td><td>1, 4, 7</td></tr>
<tr><td>Bob</td><td>2</td><td>1, 5, 8</td></tr>
<tr><td>Cy</td><td>7</td><td>2, 4, 8</td></tr>
<tr><td>Di</td><td>4</td><td>3, 5, 7</td></tr>
</tbody>
</table>
<p><b>The three boxes of a name add up to the room.</b> If the sum has two digits, only the last one counts. Where is Cy? Look into the boxes $2$, $4$ and $8$. There you find $3 + 4 + 0 = 7$:</p>
<img src="img/cells.svg" alt="nine boxes in three groups with the digits 2, 3, 4, 4, 0, 0, 0, 0 and 0; the boxes 2, 4 and 8 are blue and add up to 7, the room of Cy"/>
<p>Nowhere does it say that box $2$ has anything to do with Cy. And box $4$ belongs to Ann as well.</p>

<h3 id="construction">Who Fills the Boxes?</h3>
<p>You begin with those who have a box of their own. Only Cy uses box $2$. So Cy can wait until everything else is finished. Put Cy aside, then Di with box $3$. Now box $4$ belongs to Ann alone, and in the end Bob is left with box $1$.</p>
<p>Then go backwards. At first all boxes are $0$, and each puts into their own box just what is missing:</p>
<table class="steps words">
<thead><tr><th>name</th><th>room</th><th>the other two boxes</th><th>own box</th></tr></thead>
<tbody>
<tr><td>Bob</td><td>2</td><td>0 + 0</td><td class="result">2 in box 1</td></tr>
<tr><td>Ann</td><td>6</td><td>2 + 0</td><td class="result">4 in box 4</td></tr>
<tr><td>Di</td><td>4</td><td>0 + 0</td><td class="result">4 in box 3</td></tr>
<tr><td>Cy</td><td>7</td><td>4 + 0</td><td class="result">3 in box 2</td></tr>
</tbody>
</table>
<p>Nobody spoils anything for the ones before, because their own box belongs to nobody who has been before them. That is the same game as in the <a href="../xor-filter/index.html">filter with nine boxes</a>. With $1.23$ boxes per name it nearly always works. If you get stuck, hash all names again in another way.</p>

<h3 id="keys-outside">And If I Ask for a Stranger?</h3>
<p>Zoe doesn't work here. But hashing gives her three boxes too, for example $2$, $5$ and $7$. They contain $3 + 0 + 0 = 3$. Is she in room $3$? You can't tell.</p>
<p>So write a second digit into each box. It works in the same way, but it adds up to a secret digit that belongs to the name. First check whether the secret digit is right. If it is, believe the room as well. If not, say "I don't know".</p>
<p>With one digit a stranger slips through in one of ten cases. The demo uses eight bits for it. I asked for $100{,}000$ strangers, and $0.4$ percent got a number, one in $256$.</p>

<h3 id="updating-values">Somebody Moves</h3>
<p>Ann moves from room $6$ to room $8$. You can't simply change box $4$, since it belongs to Cy as well. So what now?</p>
<p>Remember that everybody has a box of their own, Bob the first, Cy the second, Di the third and Ann the fourth. So put up a second row of boxes with the rooms, one for each. The first row no longer tells you the room, only which of your three boxes is your own, the first, the second or the third. Then in the second row everybody has a place that belongs to nobody else. There you can write whatever you like.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether the names still change:</p>
<ul>
<li><b>The names are fixed, and there is to be a value for each.</b> Take this.</li>
<li><b>You only want to know whether a name is on the list.</b> See <a href="../xor-filter/index.html">the filter with nine boxes</a>.</li>
<li><b>Names come and go.</b> Then take a normal table, for example <a href="../cuckoo-hashing/index.html">two nests</a>. It keeps the names and needs more room.</li>
<li><b>Everybody should get a number of their own, no matter which.</b> See <a href="../perfect-hashing/index.html">a seat for everyone</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A stranger gets nonsense.</b> Without the secret digit there is always an answer, even for names that nobody has ever heard. Leave it out only if strangers are never asked for.</p>
<p><b>Nobody can be added.</b> For a new name all three boxes may be in use. Then you have to build everything again.</p>
<p><b>You can't list who is in it.</b> The names are really gone. If you need them, keep them somewhere else.</p>
<p><b>Computers don't add.</b> They use XOR, which compares bits. That is quicker, there is no carry, and you find what is missing in the same way.</p>
<p>Bernard Chazelle and three others published it in 2004. The name is a joke. It is a <a href="../bloom-filter/index.html">Bloom filter</a> that can do more.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(entries) {             # names with their values
  repeat with new hashes until all are put aside {
    pile <- empty
    while some box has only one name left {
      put (that name, that box) on the pile
      take the name away from its three boxes
    }
  }
  all boxes <- 0
  while the pile isn't empty {
    (name, own) <- take the last one off
    (a, b) <- the other two boxes of the name
    want <- secret(name) and value(name), side by side
    box[own] <- want xor box[a] xor box[b]
  }
}

look_up(name) {
  (a, b, c) <- the three boxes of the name
  x <- box[a] xor box[b] xor box[c]
  if the front part of x is secret(name)
    return the back part of x
  return "I don't know"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in names with a number each and build the book. Then ask for somebody. You see which three boxes were read. Ask for somebody who isn't in it. What do you hear?</p>
'''
demo_js = ESC + r'''

let bf = null, bfMap = null;
function bfBuild() {
    bfMap = new Map();
    const bad = [];
    document.getElementById('bfpairs').value.split(/[\n,]+/).map(s => s.trim()).filter(Boolean).forEach(line => {
        const m = line.match(/^(.+?)\s*[=:]\s*(\d+)$/);
        if (m && +m[2] < (1 << 24)) bfMap.set(m[1], +m[2]); else bad.push(line);
    });
    if (!bfMap.size) { document.getElementById('bfinfo').innerHTML = '<p>Write a name and a number, like ann=6.</p>'; bf = null; return; }
    bf = Bloomier.build(bfMap);
    let wrong = 0; for (let i = 0; i < 10000; i++) if (bf.get('\u0001probe' + i) !== null) wrong++;
    document.getElementById('bfinfo').innerHTML = '<p>' + bfMap.size + (bfMap.size === 1 ? ' name' : ' names') + ' in ' + bf.cells.length + ' boxes. ' +
        (bfMap.size < 100 ? 'There are always a few more than needed, and with so few names that shows. ' : '') + 'I also asked for 10,000 strangers, and ' + wrong + ' of them got a number.' +
        (bad.length ? ' I couldn’t read this: ' + escapeHtml(bad.join(', ')) + '.' : '') + '</p>';
    bfQuery();
}
function bfQuery() {
    if (!bf) return;
    const k = document.getElementById('bfkey').value, v = bf.get(k), [a, b, c] = bf.slots(k);
    document.getElementById('bfout').innerHTML = '<p>In the boxes ' + (a + 1) + ', ' + (b + 1) + ' and ' + (c + 1) + ' it says <b>' + (v === null ? 'I don’t know' : v) + '</b>' +
        (bfMap.has(k) ? '. That is right' : v === null ? '. Nobody of that name is in the book' : '. But nobody of that name is in the book, so this is nonsense') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bfpairs" rows="4" cols="60">ann=6, bob=2, cy=7, di=4
eve=1000, fay=65535, gus=16777215, hal=0</textarea><br/>
  <button onClick="bfBuild()">Build</button>
  <div id="bfinfo"></div>
  <label>name <input type="text" id="bfkey" value="cy" size="12" oninput="bfQuery()" /></label>
  <div id="bfout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://www.cs.princeton.edu/~chazelle/pubs/soda-rev04.pdf">The Bloomier Filter: An Efficient Data Structure for Static Support Lookup Tables</a> - Chazelle, Kilian, Rubinfeld and Tal (SODA 2004), the original paper.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/0807.0928">Bloomier Filters: A Second Look</a> - Charles and Chellapilla (ESA 2008), a simpler construction with the peeling approach used here.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1912.08258">Xor Filters: Faster and Smaller Than Bloom and Cuckoo Filters</a> - Graf and Lemire (2020), the same structure as a membership filter.</li>',
]
page('bloomier-filter/index.html', 'Bloomier Filters', body, 'cores/bloomier-filter.js', demo_js, demo_html, 'bfBuild();', further)
