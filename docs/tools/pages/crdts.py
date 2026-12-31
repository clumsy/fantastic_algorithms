import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two people count the visitors at two doors of a museum. Now and then they call each other to compare. It sounds easy, but it goes wrong quickly.</p>
<p>The same thing happens in your phone. You write a note on the train, without a signal. At home somebody changes the same note on the laptop. Later both devices find each other again. Whose version is right?</p>
<p>The usual answer is that one of them loses, or that a window asks you what to keep. But you can store the data in such a way that this question never comes up. Then you may change anything, anywhere, at any time, and in the end all copies are the same.</p>
<p>Notes on Apple phones work like that, and so do many editors in which several people write at once. Marc Shapiro and three colleagues worked out the theory in 2011.</p>
<p>I like it because it makes a hard problem go away. If nobody can disagree, nobody has to agree.</p>

<h3 id="two-doors">Two Doors</h3>
<p>Ann stands at door $A$ and Bob at door $B$. Two visitors came through $A$, and both know that. Then the line is cut. Ann counts three more, and Bob counts four.</p>
<p><b>With one number each it goes wrong.</b> Ann has $5$ and Bob has $6$. How many are there? If they add, they get $11$, and the first two are counted twice. If they take the larger one, they get $6$, and Ann's three are lost. The right answer is $9$, but you can't find it from $5$ and $6$.</p>
<p><b>So each keeps two numbers</b>, one for each door:</p>
<table class="steps">
<thead><tr><th></th><th>door A</th><th>door B</th></tr></thead>
<tbody>
<tr><td>at first, both</td><td>2</td><td>0</td></tr>
<tr><td>Ann later</td><td>5</td><td>0</td></tr>
<tr><td>Bob later</td><td>2</td><td>4</td></tr>
<tr><td>after the call, both</td><td class="result">5</td><td class="result">4</td></tr>
</tbody>
</table>
<p>For each door they take the larger number. Only Ann ever changes the first one, so the larger one is simply the newer one. $5 + 4 = 9$.</p>
<img src="img/counter.svg" alt="two copies of the counter with one number for each door; apart, Ann raises hers to 5 and Bob raises his to 4; after the call both have 5 and 4, together 9"/>

<h3 id="merging-is-a-join">Why Nothing Can Go Wrong</h3>
<p>Let them call as often as they like. Try to break it:</p>
<ul>
<li><b>They call twice.</b> The larger of $5$ and $5$ is $5$. Nothing changes.</li>
<li><b>An old message comes late.</b> It says $3$, but they already have $5$. The larger one is $5$.</li>
<li><b>Ann tells Cem, and Cem tells Bob.</b> It doesn't matter who calls whom first.</li>
</ul>
<p>So everybody who has heard the same news has the same numbers, in whatever way he heard it. That is all you need.</p>
<p><b>There is one condition.</b> The numbers may only go up. What if visitors also leave? Then keep two counters, one for those who come in and one for those who go out, and subtract. Both of them only go up.</p>

<h3 id="sets-and-add-wins">A Shopping List</h3>
<p>Milk is on the list. In the kitchen somebody crosses it out. At the same time you are on your way and add milk again, because you want to bake. Should there be milk on the list?</p>
<p>There is no right answer to that, so you have to make a rule. Most people would rather have milk twice than not at all. So adding should win.</p>
<p><b>Give every entry a number of its own.</b> The old milk is number $17$, and the new one is number $18$. Crossing out means "number $17$ is gone". Nobody has said anything about number $18$, so it stays.</p>
<p>The numbers that are gone must be remembered, at least until everybody has heard of it. If not, an old copy could bring number $17$ back.</p>

<h3 id="text">A Text</h3>
<p>Text is the hardest case. You type "very" after the fifth letter. But somebody else has just put a word at the beginning. Now the fifth letter is somewhere else.</p>
<p><b>So give every letter a name that it keeps for ever.</b> Then you don't say "after the fifth letter". You say "after the letter with this name". That is always the same place, whatever others type.</p>
<p>A letter that is deleted becomes invisible, but its name stays. Somebody might just be typing after it.</p>
<p><b>Two people type at the same place.</b> Then the names decide who comes first, and all copies follow the same rule. If one types "red" and the other "big", you get "redbig" or "bigred" on all devices, but never "rbeidg".</p>
<p>In the test three copies made $4{,}500$ changes and heard of them in different orders. In the end all three were the same.</p>

<h3 id="which-one-to-take">When to Take It</h3>
<p>Ask yourself whether somebody has to decide at once:</p>
<ul>
<li><b>People work without a connection</b>, such as with notes, lists, drawings and texts. This is what it was made for.</li>
<li><b>Computers on several continents count something</b>, such as likes. Each counts for itself and tells the others later.</li>
<li><b>There is always a connection to one server.</b> Then let the server decide the order. That is simpler, and you have less to store.</li>
<li><b>Money.</b> Don't take it. There are $100$ euros in the account, and two people take out $100$ at the same moment. Both copies would say yes. For this you need somebody who decides, such as <a href="../raft/index.html">Raft</a>.</li>
</ul>
<p><b>The same is not always the right thing.</b> All copies will be equal. But if two people rewrite one sentence, the result can be a sentence that neither of them wanted.</p>
<p><b>It takes room.</b> Names and deleted letters can be larger than the text. Libraries such as Yjs and Automerge pack them tightly, so take one of these.</p>
<p>In books this is called a CRDT, for conflict-free replicated data type. To take the larger number for each door gives the same result in every order, in every grouping, and if you do it twice. If you want to know which of two changes came first, see <a href="../vector-clocks/index.html">Vector Clocks</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a counter that only goes up, one number per door
visitor(me):     n[me] <- n[me] + 1
total():         sum of n
merge(other) {
  for each door d:
    n[d] <- max(n[d], other.n[d])
}

# a list where adding wins
add(x):          there <- there + (x, new number)
remove(x):       gone <- gone + all my numbers of x
merge(other):    join there, join gone
is_on_list(x):   some number of x isn't gone

# a text: every letter has a name
insert(name, after, letter) {
  i <- the place just after the letter "after"
  while the letter at i has a larger name:
    i <- i + 1
  put letter with name at i
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Two people share one text, but they have no connection. Change something on the left and something else on the right. Then press the button, and both have the same text. Try to delete a word on one side while you change it on the other.</p>
'''
demo_js = ESC + r'''

const cr = { a: { doc: rgaNew(), mine: [], got: 0 }, b: { doc: rgaNew(), mine: [], got: 0 } };
function crEdit(side) {
    const S = cr[side], el = document.getElementById('cr' + side), now = el.value, old = rgaText(S.doc);
    let p = 0; while (p < old.length && p < now.length && old[p] === now[p]) p++;
    let s = 0; while (s < old.length - p && s < now.length - p && old[old.length - 1 - s] === now[now.length - 1 - s]) s++;
    for (let k = old.length - s - 1; k >= p; k--) { const o = rgaDeleteOp(S.doc, k); rgaApply(S.doc, o); S.mine.push(o); }
    for (let k = p; k < now.length - s; k++) { const o = rgaInsertOp(S.doc, side, k, now[k]); rgaApply(S.doc, o); S.mine.push(o); }
    crNote();
}
// each side sends the operations it made that the other has not applied yet; they refer only to characters both have
function crSync() {
    for (const [x, y] of [['a', 'b'], ['b', 'a']]) { const X = cr[x], Y = cr[y]; X.mine.slice(Y.got).forEach(o => rgaApply(Y.doc, o)); Y.got = X.mine.length; }
    document.getElementById('cra').value = rgaText(cr.a.doc); document.getElementById('crb').value = rgaText(cr.b.doc); crNote('synced');
}
function crNote(what) {
    const ta = rgaText(cr.a.doc), tb = rgaText(cr.b.doc);
    document.getElementById('crnote').textContent = (what ? 'Connected. ' : '') + (ta === tb ? 'Both have the same text.' : 'The texts are different until they connect.') + ' Changes so far: ' + cr.a.mine.length + ' on the left, ' + cr.b.mine.length + ' on the right. Deleted letters still in memory: ' + cr.a.doc.seq.filter((e, i) => i && e.dead).length + '.';
}
function crInit() { document.getElementById('cra').value = 'The cat sat.'; crEdit('a'); crSync(); }
'''
demo_html = r'''
<div id="demo">
  <div style="display: flex; gap: 1em; flex-wrap: wrap;">
    <textarea id="cra" rows="4" cols="28" oninput="crEdit('a')"></textarea>
    <textarea id="crb" rows="4" cols="28" oninput="crEdit('b')"></textarea>
  </div>
  <button onClick="crSync()">Connect</button>
  <p id="crnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-642-24550-3_29">Conflict-Free Replicated Data Types</a> - Shapiro, Preguiça, Baquero and Zawirski (2011), SSS.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.jpdc.2010.12.006">Replicated Abstract Data Types: Building Blocks for Collaborative Applications</a> - Roh, Jeon, Kim and Lee (2011), Journal of Parallel and Distributed Computing: RGA.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3359591.3359737">Local-First Software: You Own Your Data, in Spite of the Cloud</a> - Kleppmann, Wiggins, van Hardenberg and McGranaghan (2019), Onward!</li>',
]
page('crdts/index.html', 'CRDTs: Data That Merges Without Conflicts', body, 'cores/crdts.js', demo_js, demo_html, 'crInit();', further)
