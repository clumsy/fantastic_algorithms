import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
# the demo's dictionary: the words of three or more letters in the site's post descriptions and intuition
# paragraphs when this post was written, kept in a file so that new posts do not change this page
WORDS = open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'bk-tree', 'words.txt')).read().split()
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You live $500$ km from Berlin, and a friend of yours lives at most $10$ km from you. How far is he from Berlin? Between $490$ and $510$ km.</p>
<p>So if you look for him in a list that is sorted by the distance to Berlin, you can skip almost everybody. You know nothing about them but that one number.</p>
<p>The same works for words. The distance between two words is how many letters you have to change, add or remove. From <em>cat</em> to <em>cart</em> it is one. When you type a wrong word, the computer looks for words at a distance of $1$ or $2$.</p>
<p>It also works for pictures, if you want to find the same photo saved twice. Walter Burkhard and Robert Keller had the idea in 1973, and the tree has their initials.</p>
<p>I like it because it sorts things that have no order at all.</p>

<h3 id="edges-labelled-by-distance">Eleven Words</h3>
<p>Take one word as Berlin, here <em>bat</em>. All others hang below it, sorted by their distance to <em>bat</em>. If two words have the same distance, the second one hangs below the first, again by the distance between them.</p>
<p>So where does <em>mat</em> go? Its distance to <em>bat</em> is $1$. There is <em>cat</em> already. From <em>cat</em> it is $1$ again, and there is nothing yet. So <em>mat</em> hangs there:</p>
<img src="img/tree.svg" alt="a tree of eleven words with bat at the top; each line carries the distance between the two words; a search for words close to cat follows only the blue lines and finds bat, cat, mat and cart"/>
<p><b>Everything below a line with a $4$ has the distance $4$ from the word above it.</b> That is the only rule.</p>

<h3 id="looking-for-a-word">Looking for a Word</h3>
<p>Which words are at most $1$ away from <em>cat</em>? Begin at the top:</p>
<table class="steps">
<thead><tr><th>word</th><th>distance to cat</th><th>open lines</th><th>skip</th></tr></thead>
<tbody>
<tr><td>bat</td><td class="result">1</td><td>0 to 2</td><td>4, 5</td></tr>
<tr><td>cat</td><td class="result">0</td><td>0 to 1</td><td>2</td></tr>
<tr><td>mat</td><td class="result">1</td><td>0 to 2</td><td></td></tr>
<tr><td>cart</td><td class="result">1</td><td>0 to 2</td><td>3, 4</td></tr>
</tbody>
</table>
<p>You compared four words instead of eleven, and all four are answers.</p>
<p><b>Why may you skip the line with the $4$?</b> <em>cat</em> is $1$ away from <em>bat</em>, and everything on that line is $4$ away from <em>bat</em>. So it is at least $3$ away from <em>cat</em>. That is the friend near Berlin again.</p>
<p>In general, if your word has the distance $d$ and you look for words within $k$, open the lines from $d - k$ to $d + k$.</p>

<h3 id="how-much-it-skips">How Much It Skips</h3>
<p>To compare two words takes a while, because you have to fill in a small table. So what counts is how many words you compare. For $10{,}000$ words we measured this:</p>
<table class="steps">
<thead><tr><th>at most</th><th>words compared</th></tr></thead>
<tbody>
<tr><td>0 letters off</td><td>7</td></tr>
<tr><td>1 letter off</td><td class="result">750</td></tr>
<tr><td>2 letters off</td><td>3,700</td></tr>
<tr><td>3 letters off</td><td>6,500</td></tr>
</tbody>
</table>
<p><b>It works well only if you look close by.</b> Two short words are hardly ever more than six or seven apart. If you allow $3$, you open the lines from $d - 3$ to $d + 3$, and that is almost all of them. Then you could as well read the whole list.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about the word:</p>
<ul>
<li><b>Exact words only.</b> Take a <a href="../cuckoo-hashing/index.html">hash table</a>.</li>
<li><b>Words that begin with something.</b> Sort the list, or hang the words in a tree of letters.</li>
<li><b>One or two mistakes, a few hundred thousand words.</b> This tree is good, and you can write it in twenty lines.</li>
<li><b>Millions of words, and it must be fast.</b> Store each word also with one letter missing, once for each letter. Then two words with one mistake meet at the same entry. That takes much more memory.</li>
<li><b>Points on a map.</b> Take a <a href="../kd-tree/index.html">k-d tree</a>. It uses the coordinates, and here you have none.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A detour must never be shorter.</b> The trick with Berlin needs that. The way from $a$ to $c$ may be at most as long as the way over $b$. For letters that you change, add or remove this is true. Some other ways to compare words break the rule, and then the tree silently misses answers.</p>
<p><b>Distances must be whole numbers.</b> They are the labels on the lines.</p>
<p><b>Removing a word is awkward</b>, because others hang below it. So people only mark it as removed, and build the tree again from time to time.</p>
<p><b>The order doesn't matter for the answers.</b> If you put the words in another way, the tree looks different, but it finds the same words.</p>
<p>In books a distance with these rules is called a metric, and the rule about detours is the triangle inequality. How to compute the distance between two words is in <a href="../dynamic-programming/index.html#two-sequences">Dynamic Programming</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(node, word) {
  d <- distance(word, node.word)
  if d = 0: return            # it is there already
  if node has a line with d:
    insert(the node below it, word)
  else: hang word below node on a line with d
}

look(node, word, k) {
  d <- distance(word, node.word)
  if d &lt;= k: output node.word
  for each line j below node {
    if d - k &lt;= j &lt;= d + k:
      look(the node below it, word, k)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The dictionary has the words of this site. Type a word with a mistake in it, and say how many letters may be wrong. You see the words that are close, and how many the page had to compare.</p>
'''
demo_js = ESC + '\nconst BK_WORDS = ' + json.dumps(WORDS) + ';' + r'''

let bkT = null, bkWords = [];
function bkInit() {
    bkWords = BK_WORDS;
    bkT = new BKTree(levenshtein);
    const order = bkWords.slice(); for (let i = order.length - 1; i > 0; i--) { const j = (i * 7919) % (i + 1); [order[i], order[j]] = [order[j], order[i]]; }
    order.forEach(w => bkT.insert(w));
    bkRun();
}
function bkRun() {
    const q = document.getElementById('bkq').value.trim().toLowerCase(), k = Number(document.getElementById('bkk').value), out = document.getElementById('bkout');
    if (!/^[a-z]{1,30}$/.test(q)) { out.textContent = 'Type a word of letters a to z.'; return; }
    const st = { dist: 0 }, hits = bkT.within(q, k, st), near = bkT.nearest(q, { dist: 0 });
    out.innerHTML = escapeHtml(hits.length + (hits.length === 1 ? ' word' : ' words') + ' within ' + k + ': ' + (hits.slice(0, 40).map(([w, d]) => w + ' (' + d + ')').join(', ') || 'none') + (hits.length > 40 ? ', …' : '') + '.') + '<br/>' +
        escapeHtml('The tree computed ' + st.dist + ' of ' + bkT.size + ' distances (' + (100 * st.dist / bkT.size).toFixed(1) + '%). Nearest: ' + near[0] + ' at distance ' + near[1] + '. Tree depth ' + bkT.depth() + '.');
}
'''
demo_html = r'''
<div id="demo">
  word <input id="bkq" value="algoritm" size="16" oninput="bkRun()"/>
  radius <select id="bkk" onchange="bkRun()"><option>0</option><option selected>1</option><option>2</option><option>3</option></select>
  <p id="bkout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/362003.362025">Some Approaches to Best-Match File Searching</a> - Burkhard and Keller (1973), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/502807.502808">Searching in Metric Spaces</a> - Chávez, Navarro, Baeza-Yates and Marroquín (2001), ACM Computing Surveys.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - BkTree.cpp, a contest library version.</li>',
]
page('bk-tree/index.html', 'BK-Trees: Searching by Edit Distance', body, 'cores/bk-tree.js', demo_js, demo_html, 'bkInit();', further)
