import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
# the demo's dictionary: the words of three or more letters in the site's post descriptions and intuition
# paragraphs when this post was written, kept in a file so that new posts do not change this page
WORDS = open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'bk-tree', 'words.txt')).read().split()
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You live $500$ km from Berlin, and your friend lives at most $10$ km from
you. Then he lives between $490$ and $510$ km from Berlin. To look for him, you
can forget about everybody at any other distance, without knowing anything
about them but that one number. The same works for words.</p>
<p>This post describes the BK-tree of Burkhard and Keller (1973), a tree for finding every stored item within a
given distance of a query, for any distance that is a metric with whole-number values. The usual example is
spelling correction: given a misspelled word, list the dictionary words within edit distance $1$ or $2$. The
same tree serves Hamming distance between perceptual hashes of images, to find near-duplicate photos, or between
DNA barcodes.</p>
<p>A hash table finds only exact matches and a sorted list only prefixes; the BK-tree uses nothing
but the triangle inequality to skip most of the dictionary.</p>
<p>I like it because it is a search tree that does not
need the items to have any order at all.</p>

<h3 id="edges-labelled-by-distance">Edges Labelled by Distance</h3>
<p>The first word becomes the root. To insert a word $w$, compute its distance $d$ to the root and follow the
root's edge labelled $d$, then repeat at that child, until the edge does not exist; hang $w$ there. Every node
therefore groups its descendants by their distance to it: all words under the edge labelled $j$ are at distance
exactly $j$ from the node.</p>
<p>To find the words within distance $k$ of a query $q$, compute $d = \operatorname{dist}(q, \text{node})$, report
the node if $d \le k$, and continue only into the children whose edge label $j$ satisfies $|j - d| \le k$. The
others can be skipped, because for a word $w$ under the edge $j$ the triangle inequality gives
$\operatorname{dist}(q, w) \ge |\operatorname{dist}(w, \text{node}) - \operatorname{dist}(q, \text{node})| = |j - d|$,
which is more than $k$:</p>
<img src="img/tree.svg" alt="a BK-tree of eleven short words under edit distance, rooted at bat; a search for words within 1 of cat follows only the blue edges labelled 1 and 2 from the root and 1 from cat, finds bat, cat, cart and mat, and skips the grey subtrees" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="how-much-it-skips">How Much It Skips</h3>
<p>The pruning depends on the radius. On $10{,}000$ words that mutate from a few hundred roots, so that close
neighbours exist, a search for exact matches computed $0.07\%$ of the distances, radius $1$ computed $7.5\%$,
radius $2$ about $37\%$ and radius $3$ about $65\%$. Edit distances between short words take only a few values,
so for a large radius almost every edge label is within reach. That is the general limit of metric trees: they work
well when the answers are few and close, and degrade towards a full scan as the radius approaches the typical
distance. The nearest neighbour uses the same search with a radius that shrinks to the best distance found
so far.</p>
<p>The tree does not need to be balanced, and insertion order changes its shape but not its answers. Deletion
is awkward, as in most metric trees: the usual practice is to mark items deleted and rebuild occasionally. For
very large dictionaries, a trie of the words with an automaton that tracks edit distance, or the symmetric delete
method, which stores every word with each single character deleted, can be faster, at a cost in memory.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(node, w) {
  d <- dist(w, node.word)
  if d = 0: return                        # already there
  if node has a child on edge d: insert(that child, w)
  else: add w as the child of node on edge d
}

within(node, q, k) {
  d <- dist(q, node.word)
  if d <= k: report node.word
  for each child c on edge j with d - k <= j <= d + k: within(c, q, k)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The dictionary is the $2{,}775$ words of three or more letters in this site's post descriptions and intuition
paragraphs. Type a word and a radius: the demo lists the words within that edit distance, and how many distances
the tree computed against the dictionary's size.</p>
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
