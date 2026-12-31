import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Words like "level" or "noon" read the same backwards. They are called palindromes. How many of them are hidden in a long text?</p>
<p>That depends on how you count. If the text is a million times the letter a, there are $500$ thousand million, because every piece of it is one. But most of them are the same. There are only a million <em>different</em> ones, one for each length.</p>
<p>That is no exception. In a text with a million letters there are never more than a million different palindromes. So you can write them all down, and that is what we'll do. We even get a family tree of them for nothing.</p>
<p>Biologists look for such pieces in DNA, because the molecule can fold up there.</p>
<p>I like it because the thing gives itself its name. "Eertree" is "tree", put in front of itself backwards, and that is a palindrome too.</p>

<h3 id="adding-a-character">Letter by Letter</h3>
<p>We take the word eertree and read it one letter at a time. After each letter we only ask one thing. What is the <em>longest</em> palindrome that ends here?</p>
<table class="steps words">
<thead><tr><th>letter</th><th>longest one that ends here</th><th>how it came about</th></tr></thead>
<tbody>
<tr><td>e</td><td>e</td><td>a letter alone</td></tr>
<tr><td>e</td><td>ee</td><td>e on both sides of nothing</td></tr>
<tr><td>r</td><td>r</td><td>a letter alone</td></tr>
<tr><td>t</td><td>t</td><td>a letter alone</td></tr>
<tr><td>r</td><td>rtr</td><td>r on both sides of t</td></tr>
<tr><td>e</td><td>ertre</td><td>e on both sides of rtr</td></tr>
<tr><td>e</td><td class="result">eertree</td><td>e on both sides of ertre</td></tr>
</tbody>
</table>
<p>Seven letters, seven palindromes. Look at the last column. <b>Every palindrome is a shorter one with the same letter put on both sides.</b> So each of them has a parent, and together they make a tree:</p>
<img src="img/tree.svg" alt="a tree with two roots, one for even and one for odd length; ee hangs from the even one; e, r and t hang from the odd one, and rtr, ertre and eertree follow each other below t; a dashed arrow leads from eertree to ee"/>
<p>There are two roots. From the one on the right grow those with an even number of letters, beginning with nothing at all. From the one on the left grow the odd ones, beginning with single letters.</p>

<h3 id="why-so-few">Why So Few?</h3>
<p>With each letter there can be several palindromes that end there. After the last e, for example, they are eertree, ee and e. Why do we only note the longest?</p>
<p>Because the others aren't new. The short one stands at the end of the long one. The long one is its own mirror image, so the short one stands at its beginning as well. We came past there long ago. <b>So each letter brings one new palindrome at most.</b></p>

<h3 id="nodes-and-edges">How Do You Find the Longest?</h3>
<p>Say you have read eertre, and the longest at the end is ertre. Now an e comes. Look at the letter in front of ertre. It is an e too. So you can put an e on both sides, and it becomes eertree.</p>
<p>If the letter in front were a different one, you would try the next shorter palindrome at the end. For that each has a dashed arrow to the longest one that it ends with. From eertree it leads to ee. You follow the arrows until it fits. With a single letter it always fits in the end.</p>
<p>That sounds as if it could take long. But an arrow always leads to something shorter, and each letter makes it only a little longer again. So you can't follow more arrows than there are letters. For a million letters it took $45$ thousandths of a second.</p>

<h3 id="counting-occurrences">How Often Does Each One Occur?</h3>
<p>For each letter you noted the longest palindrome that ends there. So put a mark there for each. Then go through the tree from the youngest to the oldest. Each passes its marks on along the dashed arrow, because whoever ends with eertree also ends with ee.</p>
<p>In eertree the letter e then has four marks and ee has two. That is right.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether you want to know them all or only the longest:</p>
<ul>
<li><b>All different palindromes, and how often each occurs.</b> Take this.</li>
<li><b>Only the longest one.</b> Then <a href="../manacher/index.html">look in the mirror</a>. That needs less memory.</li>
<li><b>All different pieces of a text, not only palindromes.</b> See <a href="../suffix-automaton/index.html">a small machine for all pieces</a>.</li>
<li><b>Letters come at the end and also go away again.</b> That works here too. You only need to remember what the last letter changed.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The root for the odd ones is a bit odd itself.</b> A single letter has nothing to put it around. So you pretend that there is something with length $-1$. With a letter on both sides that gives $1$. It is a trick, but it saves you special cases.</p>
<p><b>At the beginning of the text.</b> Before the first letter there is nothing. Check that before you compare.</p>
<p><b>Many different letters.</b> Each place in the tree has a way for every letter. With $26$ letters a small table is fine. With all characters in the world take a list.</p>
<p>Mikhail Rubinchik and Arseny Shur published it in 2015. In books it is also called a palindromic tree, and the dashed arrows are suffix links.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fits(p, i) {        # a palindrome at the end that has
  while text[i - length(p) - 1] != text[i]     # the
    p <- arrow(p)      # new letter in front of it
  return p
}

read(c) {            # c is the new letter, at place i
  p <- fits(last, i)
  if p has a child with c {
    last <- that child                  # not new
  } else {
    q <- a new place, two longer than p
    if q has length 1
      arrow(q) <- the even root
    else
      arrow(q) <- the child with c
                  of fits(arrow(p), i)
    q becomes the child of p with c
    last <- q
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in a word. You see all the different palindromes in it, how often each occurs, and the longest one that it ends with. Try TOMATO. It has six letters but only four palindromes. Which letters brought nothing new?</p>
'''
demo_js = ESC + r'''

function eerRun() {
    const s = document.getElementById('eerin').value, out = document.getElementById('eerout');
    const t = Eertree.build(s), occ = t.occurrences(), words = t.palindromes();
    const name = v => v < 2 ? 'nothing' : escapeHtml(words[v]);
    let rows = '';
    for (let v = 2; v < t.len.length && v < 202; v++) rows += '<tr><td style="font-family: monospace;">' + escapeHtml(words[v]) + '</td><td>' + t.len[v] + '</td><td>' + occ[v] + '</td><td style="font-family: monospace;">' + name(t.link[v]) + '</td></tr>';
    const longest = t.len.slice(2).reduce((b, L, i) => L > t.len[b] ? i + 2 : b, 2);
    out.innerHTML = '<p>' + s.length + ' letters, ' + t.distinct() + ' different palindrome' + (t.distinct() === 1 ? '' : 's') + (t.distinct() ? ', and the longest is <span style="font-family: monospace;">' + escapeHtml(words[longest]) + '</span>' : '') + '.</p>' +
        (rows ? '<table class="trace"><tr><th>palindrome</th><th>letters</th><th>how often</th><th>ends with</th></tr>' + rows + '</table>' : '') +
        (t.len.length > 202 ? '<p>These are the first 200.</p>' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>word <input type="text" id="eerin" value="eertree" size="40" oninput="eerRun()" /></label>
  <div id="eerout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/j.ejc.2017.07.021">EERTREE: An Efficient Data Structure for Processing Palindromes in Strings</a> - Rubinchik and Shur (2018), the paper that named and analysed the structure; also on <a rel="external" href="https://arxiv.org/abs/1506.04862">arXiv</a>.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Palindrome_tree">Palindrome tree</a> - Wikipedia.</li>',
]
page('eertree/index.html', 'Eertrees', body, 'cores/eertree.js', demo_js, demo_html, 'eerRun();', further)
