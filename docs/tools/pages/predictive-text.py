import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Type "th" on a phone and it suggests "the". It doesn't search a
dictionary between two key presses. The answer was written down long
before you typed.</p>
<p>It sits in a trie, a tree of shared beginnings, in which every node
remembers the best word below it. After any prefix the suggestion is ready by the
time the last letter has been followed, with no search over the
vocabulary. Keying the same trie by phone digits instead of letters
gives T9, the predictive text of old mobile phones. I'm fond of it
because the whole precomputation is one comparison per letter of every
word.</p>

<h3 id="the-trie">The Trie</h3>
<p>Store the vocabulary in a trie, one edge per letter, with each word's
frequency at its node. When a word is inserted, every node on its path
is a prefix of it, so offer the word to each of them: a node keeps the
word if it is more frequent than the one it already has. Here is a
small vocabulary; each node shows its best word in gray:</p>
<img src="img/trie.svg" alt="a trie of the, then, they, this, tree, trie, to and toe with the best completion at every node" style="display: block; width: 60%; margin: 2em auto;"/>
<p>Typing "th" (blue) suggests "the": among the, then, they and this it
has the highest count. Typing "tr" suggests "tree" over "trie". Lookup
follows one edge per typed letter, so it costs the length of the prefix,
whatever the size of the vocabulary. Ties are broken alphabetically so
the answer is deterministic.</p>

<h3 id="more-than-one">More Than One Suggestion</h3>
<p>Phones usually show three suggestions. Storing the top three words
at every node works the same way: merge the new word into the node's
short list. The demo's code keeps only the best one and collects the
rest from the prefix's subtree on demand, which is fast enough for a
vocabulary of a few thousand words.</p>

<h3 id="t9">T9</h3>
<p>On a phone keypad each digit stands for three or four letters: 2
for abc, 3 for def, and so on. Insert every word under its digit
sequence instead of its letters, so "good" and "home" both live at
4663. The best word at a node is then the most frequent word whose
first keys are those digits, and one key press per letter is enough to
type it most of the time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(word, freq) {
  node <- root; offer(root)
  for c in word {
    node <- child(node, key(c)), created if missing
    offer(node)                   # if freq beats node.best, node.best <- word
  }
}

complete(prefix) {
  node <- root
  for c in prefix: node <- child(node, key(c)), or return none
  return node.best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a short list of common English words is weighted by its
position in the list. Type letters, or digits for T9.</p>
'''
demo_js = ESC + r'''

const PT_WORDS = ('the of and to a in is it you that he was for on are with as i his they be at one have this from or had by hot word but what some we can out other were all there when up use your how said an each she which do their time if will way about many then them write would like so these her long make thing see him two has look more day could go come did number sound no most people my over know water than call first who may down side been now find any new work part take get place made live where after back little only round man year came show every good me give our under name very through just form sentence great think say help low line differ turn cause much mean before move right boy old too same tell does set three want air well also play small end put home read hand port large spell add even land here must big high such follow act why ask men change went light kind off need house picture try us again animal point mother world near build self earth father head stand own page should country found answer school grow study still learn plant cover food sun four between state keep eye never last let thought city tree cross farm hard start might story saw far sea draw left late run while press close night real life few north open seem together next white children begin got walk example ease paper group always music those both mark often letter until mile river car feet care second book carry took science eat room friend began idea fish mountain stop once base hear horse cut sure watch color face wood main enough plain girl usual young ready above ever red list though feel talk bird soon body dog family direct pose leave song measure door product black short numeral class wind question happen complete ship area half rock order fire south problem piece told knew pass since top whole king space heard best hour better true during hundred five remember step early hold west ground interest reach fast verb sing listen six table travel less morning ten simple several vowel toward war lay against pattern slow center love person money serve appear road map rain rule govern pull cold notice voice unit power town fine certain fly fall lead cry dark machine note wait plan figure star box noun field rest correct able pound done beauty drive stood contain front teach week final gave green oh quick develop ocean warm free minute strong special mind behind clear tail produce fact street inch multiply nothing course stay wheel full force blue object decide surface deep moon island foot system busy test record boat common gold possible plane stead dry wonder laugh thousand ago ran check game shape equate miss brought heat snow tire bring yes distant fill east paint language among').split(' ');
const ptVocab = PT_WORDS.map((w, i) => [w, Math.round(100000 / (i + 1))]);
const ptLetters = new Completer(ptVocab), ptT9 = new Completer(ptVocab, t9key);
function ptRun() {
    const raw = document.getElementById('ptin').value.toLowerCase().trim(), out = document.getElementById('ptout');
    const digits = /^[2-9]+$/.test(raw), tr = digits ? ptT9 : ptLetters;
    if (!raw) { out.innerHTML = '<p>type a prefix</p>'; return; }
    const top = tr.topK(raw, 5);
    const steps = [];
    for (let i = 1; i <= raw.length; i++) steps.push('<tr><td style="font-family: monospace;">' + escapeHtml(raw.slice(0, i)) + '</td><td>' + escapeHtml(tr.complete(raw.slice(0, i)) || '—') + '</td></tr>');
    out.innerHTML = '<p>' + (digits ? 'T9 keys ' : 'Prefix ') + '<b>' + escapeHtml(raw) + '</b>: ' + (top.length ? top.map((w, i) => i ? escapeHtml(w) : '<b>' + escapeHtml(w) + '</b>').join(', ') : 'no word in the vocabulary') + '</p>' +
        '<table class="trace"><tr><th>typed</th><th>suggestion</th></tr>' + steps.join('') + '</table><p>' + PT_WORDS.length + ' words in the vocabulary.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>type <input type="text" id="ptin" value="th" size="16" oninput="ptRun()" /></label> (letters, or digits 2-9 for T9, e.g. 4663)
  <div id="ptout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Trie">Trie</a> - Wikipedia.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/T9_(predictive_text)">T9 (predictive text)</a> - Wikipedia, on the keypad system.</li>',
 '<li><a rel="external" href="https://jilljenn.github.io/tryalgo/">tryalgo</a> - the code of Dürr and Vie\'s <em>Competitive Programming in Python</em>, whose predictive-text problem this post follows.</li>',
]
page('predictive-text/index.html', 'Predictive Text', body, 'cores/predictive-text.js', demo_js, demo_html, 'ptRun();', further)
