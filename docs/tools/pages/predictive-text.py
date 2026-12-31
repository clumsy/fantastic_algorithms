import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You type "th", and your phone suggests "the". It knows tens of thousands of words. How can it be so quick?</p>
<p>It could go through all words that begin with "th" and take the most frequent. But it would have to do that again after every letter, and you type fast.</p>
<p>So it doesn't look for anything at all. The answer has been lying there since yesterday. For every beginning somebody has written a note with the best word for it.</p>
<p>The box of a search engine works like that too, and so did the old mobile phones on which you typed whole words with nine keys.</p>
<p>I like it because all the work is done beforehand, and there is hardly any of it. One glance per letter, and that is all.</p>

<h3 id="the-trie">Five Words</h3>
<p>Let us take only five words. Next to each stands how often people use it: to $40$, tree $6$, the $50$, this $25$, they $30$.</p>
<p>Words with the same beginning share their way. "The", "this" and "they" all begin at t and go on to th. At each stop hangs a note for the best word. When a new word goes along its way, it looks at every note. If it is more frequent than the word on it, it writes its own name there:</p>
<table class="steps words">
<thead><tr><th>new word</th><th>note at t</th><th>note at th</th><th>note at tr</th></tr></thead>
<tbody>
<tr><td>to, 40</td><td>to</td><td></td><td></td></tr>
<tr><td>tree, 6</td><td>to</td><td></td><td>tree</td></tr>
<tr><td>the, 50</td><td class="result">the</td><td class="result">the</td><td>tree</td></tr>
<tr><td>this, 25</td><td>the</td><td>the</td><td>tree</td></tr>
<tr><td>they, 30</td><td>the</td><td>the</td><td>tree</td></tr>
</tbody>
</table>
<p>In the end it looks like this. The grey word is the one on the note:</p>
<img src="img/trie.svg" alt="a tree of beginnings; from the start t leads to th, to and tr, th leads to the and thi, and so on; under every beginning stands its best word in grey, and th with the is blue"/>
<p>Now somebody types t and h. You follow two lines, stand at "th" and read the note. <b>It makes no difference whether there are five words or five million.</b> You only follow as many lines as letters were typed.</p>

<h3 id="more-than-one">Three Suggestions</h3>
<p>Your phone usually shows three words. Then the three best stand on each note. A new word looks whether it belongs among them. If so, it pushes the last one out.</p>
<p>Everything else stays the same. The notes get a bit longer, and the way to them doesn't.</p>

<h3 id="t9">Nine Keys</h3>
<p>Old phones had only number keys, and on each of them stood three or four letters. For "home" you pressed 4, 6, 6, 3. But "good" has the same keys:</p>
<table class="steps words">
<thead><tr><th>key</th><th>4</th><th>6</th><th>6</th><th>3</th></tr></thead>
<tbody>
<tr><td>letters</td><td>g h i</td><td>m n o</td><td>m n o</td><td>d e f</td></tr>
<tr><td>good</td><td>g</td><td>o</td><td>o</td><td>d</td></tr>
<tr><td>home</td><td>h</td><td>o</td><td>m</td><td>e</td></tr>
</tbody>
</table>
<p>You don't need a new idea for that. The words simply go along keys, not letters. Then "good" and "home" end at the same stop, and the more frequent one is on the note. With another key you got to the next one.</p>
<p>So one press per letter was enough most of the time. The method was called T9, for "text on nine keys".</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what is to be suggested:</p>
<ul>
<li><b>The end of a word that has been begun,</b> from a fixed list. Take this.</li>
<li><b>The list hardly ever changes, and memory is short.</b> Then sort the words. All those with the same beginning stand side by side, and you find them <a href="../binary-search/index.html">as in a dictionary</a>. But the best of them isn't on top.</li>
<li><b>A word with a typing mistake.</b> Then the beginning is no help. See <a href="../bk-tree/index.html">words close to each other</a>.</li>
<li><b>Many words are to be found in one long text.</b> See <a href="../aho-corasick/index.html">all words at once</a>.</li>
<li><b>The next word,</b> before a letter has been typed. Then you have to know what usually comes after what. Phones today use small neural networks for that.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Taking a word away is harder than adding one.</b> If "the" disappears, a new word has to go on the note at "th". But the note doesn't say who was second. You have to look at the stops below it, from the bottom up.</p>
<p><b>Equal numbers.</b> If two words are equally frequent, decide by the alphabet. Otherwise the suggestion depends on which word came first.</p>
<p><b>It needs memory.</b> Each stop has its own note. Store a number on it, not the word itself.</p>
<p><b>Everybody types differently.</b> Phones count along. If you often write "tomorrow", its number grows, and it goes along its way once more.</p>
<p>In books such a tree of beginnings is called a trie. The word comes from "retrieval", and most people say it like "try".</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(word, how_often) {
  stop <- the start
  for each letter of the word {
    stop <- the next stop for this letter,
            build it if there is none
    if how_often > stop.how_often {
      stop.note <- word
      stop.how_often <- how_often
    }
  }
}

suggest(typed) {
  stop <- the start
  for each letter typed {
    stop <- the next stop for this letter
    if there is none: return nothing
  }
  return stop.note
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Behind this box are a few hundred frequent English words. Type letters and watch the suggestion change. Then type $4663$, as on an old phone. Which word comes first, and which next?</p>
'''
demo_js = ESC + r'''

const PT_WORDS = ('the of and to a in is it you that he was for on are with as i his they be at one have this from or had by hot word but what some we can out other were all there when up use your how said an each she which do their time if will way about many then them write would like so these her long make thing see him two has look more day could go come did number sound no most people my over know water than call first who may down side been now find any new work part take get place made live where after back little only round man year came show every good me give our under name very through just form sentence great think say help low line differ turn cause much mean before move right boy old too same tell does set three want air well also play small end put home read hand port large spell add even land here must big high such follow act why ask men change went light kind off need house picture try us again animal point mother world near build self earth father head stand own page should country found answer school grow study still learn plant cover food sun four between state keep eye never last let thought city tree cross farm hard start might story saw far sea draw left late run while press close night real life few north open seem together next white children begin got walk example ease paper group always music those both mark often letter until mile river car feet care second book carry took science eat room friend began idea fish mountain stop once base hear horse cut sure watch color face wood main enough plain girl usual young ready above ever red list though feel talk bird soon body dog family direct pose leave song measure door product black short numeral class wind question happen complete ship area half rock order fire south problem piece told knew pass since top whole king space heard best hour better true during hundred five remember step early hold west ground interest reach fast verb sing listen six table travel less morning ten simple several vowel toward war lay against pattern slow center love person money serve appear road map rain rule govern pull cold notice voice unit power town fine certain fly fall lead cry dark machine note wait plan figure star box noun field rest correct able pound done beauty drive stood contain front teach week final gave green oh quick develop ocean warm free minute strong special mind behind clear tail produce fact street inch multiply nothing course stay wheel full force blue object decide surface deep moon island foot system busy test record boat common gold possible plane stead dry wonder laugh thousand ago ran check game shape equate miss brought heat snow tire bring yes distant fill east paint language among').split(' ');
const ptVocab = PT_WORDS.map((w, i) => [w, Math.round(100000 / (i + 1))]);
const ptLetters = new Completer(ptVocab), ptT9 = new Completer(ptVocab, t9key);
function ptRun() {
    const raw = document.getElementById('ptin').value.toLowerCase().trim(), out = document.getElementById('ptout');
    const digits = /^[2-9]+$/.test(raw), tr = digits ? ptT9 : ptLetters;
    if (!raw) { out.innerHTML = '<p>Type something.</p>'; return; }
    const top = tr.topK(raw, 5);
    const steps = [];
    for (let i = 1; i <= raw.length; i++) steps.push('<tr><td style="font-family: monospace;">' + escapeHtml(raw.slice(0, i)) + '</td><td>' + escapeHtml(tr.complete(raw.slice(0, i)) || '—') + '</td></tr>');
    out.innerHTML = '<p>' + (digits ? 'Keys ' : 'Begins with ') + '<b>' + escapeHtml(raw) + '</b>: ' + (top.length ? top.map((w, i) => i ? escapeHtml(w) : '<b>' + escapeHtml(w) + '</b>').join(', ') : 'no such word') + '</p>' +
        '<table class="trace"><tr><th>typed</th><th>on the note</th></tr>' + steps.join('') + '</table><p>' + PT_WORDS.length + ' words in all.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>type <input type="text" id="ptin" value="th" size="16" oninput="ptRun()" /></label> (letters, or the keys 2 to 9)
  <div id="ptout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Trie">Trie</a> - Wikipedia.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/T9_(predictive_text)">T9 (predictive text)</a> - Wikipedia, on the keypad system.</li>',
 '<li><a rel="external" href="https://jilljenn.github.io/tryalgo/">tryalgo</a> - the code of Dürr and Vie\'s <em>Competitive Programming in Python</em>, whose predictive-text problem this post follows.</li>',
]
page('predictive-text/index.html', 'Predictive Text', body, 'cores/predictive-text.js', demo_js, demo_html, 'ptRun();', further)
