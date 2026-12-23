import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A million copies of the letter a contain about $500$ billion
palindromes, one for every pair of ends. But only a million of them are
different. No string of length $n$ has more than $n$ distinct
palindromes, so you can keep every one of them.</p>
<p>The eertree, or palindromic tree, does that. It has one node for every
distinct palindrome in a string and is built one character at a time in
$O(n)$ total. It answers how many distinct palindromes there are, how often
each occurs, and what the longest palindromic suffix of every prefix
is. <a href="../manacher/index.html">Manacher's Algorithm</a> finds
the longest palindrome at each centre, but does not identify which
palindromes are the same. I'm fond of the eertree because, like a
suffix automaton, it is built online with suffix links, and it fits in
thirty lines.</p>

<h3 id="nodes-and-edges">Nodes and Edges</h3>
<p>Each node is a palindrome. An edge labelled $c$ from node $u$ leads
to the palindrome $c\,u\,c$. Two roots start the chains: one of length
$0$ for even palindromes, and an imaginary one of length $-1$ for odd
palindromes, so that wrapping it with $c$ gives the single character
$c$. Each node also has a <em>suffix link</em> (dashed) to its longest
proper suffix that is a palindrome. Here is the eertree of "eertree",
with links to the length-$0$ root left out:</p>
<img src="img/tree.svg" alt="the eertree of eertree with seven palindrome nodes" style="display: block; width: 40%; margin: 2em auto;"/>
<p>Its seven distinct palindromes are e, r, t, ee, rtr, ertre and
eertree. The link of "eertree" goes to "ee", its longest palindromic
suffix.</p>

<h3 id="adding-a-character">Adding a Character</h3>
<p>Keep the node of the longest palindromic suffix of the string read
so far. When character $c$ arrives at position $i$, a new longest
palindromic suffix must be $c\,X\,c$ for some palindromic suffix $X$
of the old string. Walk suffix links from the current node until the
character just before $X$, at position $i - |X| - 1$, equals $c$. The
length $-1$ root always succeeds, since then that position is $i$
itself.</p>
<ul>
<li>If $X$ already has an edge $c$, the palindrome is not new.</li>
<li>Otherwise create the node $c\,X\,c$. Its suffix link is found the
same way: continue walking from $X$'s suffix link to the next
palindrome that can be wrapped with $c$, and take its $c$ child.
Single characters link to the length-$0$ root.</li>
</ul>
<p>Why is the longest one the only palindrome that can be new? Any
shorter palindrome at the end of the string lies inside the longest one.
The longest one reads the same backwards, so the shorter one also stands
at its beginning, and it was found there earlier. So each character adds
at most one node, which proves the bound of $n$ distinct palindromes.</p>
<p>The walks are paid for by depth along the
suffix-link chain, which grows by at most one per step, as in the KMP
argument, so the total is $O(n)$. On $10^6$ random characters from
$\{a, b\}$ the demo's code built the tree in $45$ milliseconds in
Node and found $6{,}275$ distinct palindromes; on $10^6$ copies of
"a", with $10^6$ of them, it took $144$ milliseconds.</p>

<h3 id="counting-occurrences">Counting Occurrences</h3>
<p>Each position ends exactly one longest palindromic suffix, so count
it there. Every occurrence of a palindrome $P$ is also an occurrence of
$P$'s suffix link, and of that one's link, and so on. Processing nodes
from newest to oldest and adding each count to its suffix link's gives
the total occurrences of every palindrome. A suffix link always points
to an older node, so each count is final before it is passed on. In
"eertree", "e" occurs $4$ times and "ee" twice.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>climb(v, i) {                  # longest suffix palindrome of v's chain wrappable at i
  while s[i - len(v) - 1] != s[i]: v <- link(v)
  return v
}

add(c) {                       # s[i] = c
  let cur = climb(last, i)
  if cur has edge c { last <- edge(cur, c); return }
  let w = new node with len(w) = len(cur) + 2
  link(w) <- (len(w) = 1) ? root0 : edge(climb(link(cur), i), c)
  edge(cur, c) <- w
  last <- w
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can type a string and see every distinct palindrome in it,
in order of appearance, with its number of occurrences and suffix
link.</p>
'''
demo_js = ESC + r'''

function eerRun() {
    const s = document.getElementById('eerin').value, out = document.getElementById('eerout');
    const t = Eertree.build(s), occ = t.occurrences(), words = t.palindromes();
    const name = v => v === 0 ? '(len −1)' : v === 1 ? '(len 0)' : escapeHtml(words[v]);
    let rows = '';
    for (let v = 2; v < t.len.length && v < 202; v++) rows += '<tr><td style="font-family: monospace;">' + escapeHtml(words[v]) + '</td><td>' + t.len[v] + '</td><td>' + occ[v] + '</td><td style="font-family: monospace;">' + name(t.link[v]) + '</td></tr>';
    const longest = t.len.slice(2).reduce((b, L, i) => L > t.len[b] ? i + 2 : b, 2);
    out.innerHTML = '<p>' + t.distinct() + ' distinct palindromes in ' + s.length + ' characters' + (t.distinct() ? '; the longest is <span style="font-family: monospace;">' + escapeHtml(words[longest]) + '</span>' : '') + '.</p>' +
        (rows ? '<table class="trace"><tr><th>palindrome</th><th>length</th><th>occurrences</th><th>suffix link</th></tr>' + rows + '</table>' : '') +
        (t.len.length > 202 ? '<p>(first 200 shown)</p>' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>string <input type="text" id="eerin" value="eertree" size="40" oninput="eerRun()" /></label>
  <div id="eerout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/j.ejc.2017.07.021">EERTREE: An Efficient Data Structure for Processing Palindromes in Strings</a> - Rubinchik and Shur (2018), the paper that named and analysed the structure; also on <a rel="external" href="https://arxiv.org/abs/1506.04862">arXiv</a>.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Palindrome_tree">Palindrome tree</a> - Wikipedia.</li>',
]
page('eertree/index.html', 'Eertrees', body, 'cores/eertree.js', demo_js, demo_html, 'eerRun();', further)
