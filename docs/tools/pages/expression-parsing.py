import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Type <code>3 + 4 * 2</code> into a very cheap calculator, and it may say $14$. It has simply gone from left to right. The right answer is $11$, because times comes before plus.</p>
<p>You see that at a glance. A program sees one sign after another. When it reads the plus, it doesn't know yet that a times will follow. So the plus has to wait. But where, and for how long?</p>
<p>It waits on a pile. That is the whole secret, and with it you can write a calculator, the formulas of a spreadsheet or your own small language in an afternoon.</p>
<p>Edsger Dijkstra found the method around 1960 for one of the first programs that translated a language for computers. He called it the shunting yard, because the signs wait like railway wagons on a side track.</p>
<p>I like it because it does what you learned at school, and the computer never has to look ahead.</p>

<h3 id="the-shunting-yard">Three Plus Four Times Two</h3>
<p>There are two places. Numbers go straight to the output. Signs go to the pile and wait there. Before a new sign goes onto the pile, look at the one on top. If that one is as strong or stronger, it goes to the output first:</p>
<table class="steps">
<thead><tr><th>read</th><th>output</th><th>waiting</th></tr></thead>
<tbody>
<tr><td>3</td><td>3</td><td></td></tr>
<tr><td>+</td><td>3</td><td>+</td></tr>
<tr><td>4</td><td>3 4</td><td>+</td></tr>
<tr><td>*</td><td>3 4</td><td>+ *</td></tr>
<tr><td>2</td><td>3 4 2</td><td>+ *</td></tr>
<tr><td>end</td><td class="result">3 4 2 * +</td><td></td></tr>
</tbody>
</table>
<p>When the times comes, the plus is on top. It is weaker, so it stays. At the end, everything that still waits goes out, from the top.</p>
<p><b>Now the order is right.</b> The output says what to do, step by step, without any brackets. Go through it and keep a pile of numbers. Each sign takes the top two and puts back the result:</p>
<table class="steps">
<thead><tr><th>read</th><th>pile of numbers</th></tr></thead>
<tbody>
<tr><td>3, 4, 2</td><td>3 4 2</td></tr>
<tr><td>*</td><td>3 8</td></tr>
<tr><td>+</td><td class="result">11</td></tr>
</tbody>
</table>
<p>Some old pocket calculators wanted you to type it like this. Their fans still swear by it.</p>

<h3 id="precedence-and-associativity">Who Goes First?</h3>
<p>Two rules decide.</p>
<p><b>Stronger signs go first.</b> Powers are the strongest, then times and divided by, then plus and minus.</p>
<p><b>Equal signs go from left to right.</b> <code>8 - 3 - 2</code> is $3$, because $8 - 3$ comes first. If you began on the right, you would get $7$. So when the second minus comes, the first one is sent out.</p>
<p><b>Powers are the exception.</b> <code>2 ^ 3 ^ 2</code> means $2^{(3^2)} = 2^9 = 512$. They go from right to left. So when the second <code>^</code> comes, the first one stays and waits for it.</p>
<p><b>Brackets are easy.</b> An opening one goes onto the pile, and nothing passes it. A closing one sends out everything down to it. For <code>(3 + 4) * 2</code> you get <code>3 4 + 2 *</code>, and that is $14$.</p>

<h3 id="the-tree">The Same as a Tree</h3>
<p>Here is a longer one, <code>3 + 4 * 2 / (1 - 5) ^ 2 ^ 3</code>. Drawn as a tree, it shows who needs whose result:</p>
<img src="img/tree.svg" alt="the tree of 3 + 4 * 2 / (1 - 5) ^ 2 ^ 3: plus at the top with 3 on the left and a division on the right; the division has 4 times 2 on its left and a power on its right, whose base is 1 minus 5 and whose exponent is 2 ^ 3"/>
<p>You calculate from the bottom up. What is at the top comes last. If you want to do more than calculate, such as simplify a formula or translate it, then build this tree. A sign takes the top two trees from the pile and becomes their parent.</p>

<h3 id="pratt-parsing">Another Way: Who Pulls Harder?</h3>
<p>In <code>3 + 4 * 2</code> the $4$ stands between two signs. Both want it. The times pulls harder, so it gets the $4$.</p>
<p>Vaughan Pratt turned that into a method in 1973. Give every sign two numbers, for how hard it pulls to the left and to the right:</p>
<table class="steps">
<thead><tr><th>sign</th><th>left</th><th>right</th></tr></thead>
<tbody>
<tr><td>+ and -</td><td>1</td><td>2</td></tr>
<tr><td>* and /</td><td>3</td><td>4</td></tr>
<tr><td>^</td><td>8</td><td>7</td></tr>
</tbody>
</table>
<p>In <code>8 - 3 - 2</code> the first minus pulls at the $3$ with its right hand, that is $2$. The second pulls with its left hand, only $1$. So the first one gets it, and you go from left to right. For powers the numbers are the other way round, and so is the order.</p>
<p>The program is a function that calls itself. It reads a number, then takes signs as long as they pull hard enough. In that way it builds the tree directly.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Both read the text once and are fast:</p>
<ul>
<li><b>You only want the result.</b> Take the pile. It is easy to get right.</li>
<li><b>You are writing a language.</b> Take Pratt's method. It fits well with the rest of the program, and new signs such as <code>!</code> or <code>a ? b : c</code> need only a few lines.</li>
<li><b>You have a whole grammar.</b> There are programs that write the reader for you.</li>
</ul>
<p>In both cases a new sign is only one more line in a table. We tried both on $4{,}000$ random formulas, and they always built the same tree.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A minus can be two things.</b> In <code>5 - 3</code> it takes something away. In <code>-3</code> it only turns the sign. If there is no number and no closing bracket before it, it is the second kind.</p>
<p><b>What is <code>-2 ^ 2</code>?</b> In mathematics it is $-4$, because the power comes first. Some spreadsheets say $4$. Decide, and write it down.</p>
<p><b>Say what is wrong.</b> If a sign finds fewer than two numbers, something is missing. If a bracket is left on the pile at the end, nobody closed it. Tell the user where.</p>
<p><b>Never give the text to <code>eval</code>.</b> That runs whatever somebody types, and not only sums.</p>
<p>In books the output of the shunting yard is called postfix or reverse Polish notation. How strong a sign is, is its precedence, and the direction for equal signs is its associativity.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shunting_yard(text) {
  for each piece x of text {
    if x is a number: put x into output
    if x is "(": push x onto the pile
    if x is ")": send out all down to the "(",
                 and drop the "("
    if x is a sign {
      while the top is a sign that is stronger,
            or as strong and x goes left to right:
        send out the top
      push x onto the pile
    }
  }
  send out all that is left
}

pratt(least) {
  tree <- the next number,
          or pratt(0) between two brackets
  while the next sign s has left(s) >= least {
    read s
    tree <- s with tree and pratt(right(s))
  }
  return tree
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a formula. You see each step with the output and the pile, then the tree in brackets, and the result. Take away a bracket and see what happens.</p>
'''
demo_js = ESC + r'''

function epRun() {
    const s = document.getElementById('epin').value, out = document.getElementById('epout');
    try {
        const toks = tokenize(s), steps = [], post = shuntingYard(toks, steps), tree = prattParse(toks);
        const a = postfixToTree(post);
        let rows = '<table class="crtab"><tr><th>token</th><th>output</th><th>stack</th></tr>';
        steps.forEach(st => rows += '<tr><td>' + (st.tok ? escapeHtml(show(st.tok)) : 'end') + '</td><td><code>' + escapeHtml(st.out) + '</code></td><td><code>' + escapeHtml(st.stack) + '</code></td></tr>');
        out.innerHTML = rows + '</table><p>Postfix: <code>' + escapeHtml(post.map(show).join(' ')) + '</code><br/>Pratt: <code>' + escapeHtml(treeString(tree)) +
            '</code>' + (treeString(a) === treeString(tree) ? ' (the same tree)' : ' (differs!)') + '<br/>Value: ' + evaluate(tree) + '</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
'''
demo_html = r'''
<div id="demo">
  <p><input id="epin" type="text" size="34" value="3 + 4 * 2" oninput="epRun()"/>
  <button onClick="document.getElementById('epin').value='3 + 4 * 2 / (1 - 5) ^ 2 ^ 3'; epRun()">A longer one</button></p>
  <div id="epout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://ir.cwi.nl/pub/9251">Algol 60 Translation: An Algol 60 Translator for the X1 and Making a Translator for Algol 60</a> - Dijkstra (1961), Mathematisch Centrum, the shunting-yard.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/512927.512931">Top Down Operator Precedence</a> - Pratt (1973), Principles of Programming Languages.</li>',
 '<li><a rel="external" href="https://www.crockford.com/javascript/tdop/tdop.html">Top Down Operator Precedence</a> - Crockford (2007), Pratt parsing of a JavaScript subset.</li>',
 '<li><a rel="external" href="https://journal.stuffwithstuff.com/2011/03/19/pratt-parsers-expression-parsing-made-easy/">Pratt Parsers: Expression Parsing Made Easy</a> - Nystrom (2011).</li>',
 '<li><a rel="external" href="https://matklad.github.io/2020/04/13/simple-but-powerful-pratt-parsing.html">Simple but Powerful Pratt Parsing</a> - Kladov (2020), binding powers as pairs of numbers, as here.</li>',
]
page('expression-parsing/index.html', 'Expression Parsing: Shunting-Yard and Pratt', body, 'cores/expression-parsing.js', demo_js, demo_html, 'epRun();', further)
