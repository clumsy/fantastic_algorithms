import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Type <code>3 + 4 * 2</code> into a very cheap calculator, and it may say $14$. It has simply
calculated from left to right. The right answer is $11$, because the times comes first. So the
plus has to wait until it is clear what follows. Where does it wait? On a stack.</p>
<p>This post describes two ways to parse arithmetic such as <code>3 + 4 * 2 / (1 - 5) ^ 2 ^ 3</code> into the tree
that says what is computed first: Edsger Dijkstra's shunting-yard algorithm, from his 1961 report on the ALGOL 60 compiler
for the X1 computer, and Vaughan Pratt's top-down operator precedence, from 1973. Both read the tokens once, from left to
right, in linear time, and both are driven by a small table of operators, so a new operator is one more row rather
than new code.</p>
<p>Calculators, spreadsheet formulas and template languages use them, and the hand-written parsers of
production compilers handle binary operators with the same kind of precedence loop.</p>
<p>I like them because the rules every pupil learns,
multiplication before addition and powers from the right, turn into a stack and a loop of a few lines.</p>

<h3 id="precedence-and-associativity">Precedence and Associativity</h3>
<p>Two rules decide where the parentheses go when none are written. <em>Precedence</em> says which operator binds
more tightly: <code>*</code> and <code>/</code> before <code>+</code> and <code>-</code>, and <code>^</code> before both. <em>Associativity</em> settles ties
between equal operators: <code>2 - 3 - 4</code> means $(2 - 3) - 4 = -5$, left to right, but <code>2 ^ 3 ^ 2</code> means
$2^{(3^2)} = 512$, right to left. A minus sign with nothing on its left is negation, which binds more tightly than
<code>*</code> but less than <code>^</code>, so <code>-2 ^ 2</code> is $-(2^2) = -4$. With these rules the example is this tree, evaluated from the
leaves up to $3 + 8 / (-4)^8 = 3 + 8/65536 = 3.0001220703125$:</p>
<img src="img/tree.svg" alt="the tree of 3 + 4 * 2 / (1 - 5) ^ 2 ^ 3: plus at the root with 3 on the left and a division on the right; the division has 4 times 2 on its left and a power on its right, whose base is 1 minus 5 and whose exponent is the power 2 ^ 3" style="display: block; width: 36%; margin: 2em auto;"/>

<h3 id="the-shunting-yard">The Shunting-Yard</h3>
<p>Dijkstra's algorithm moves tokens from the input to an output list in postfix order, where every operator
follows its two operands, using a stack of operators that are waiting, like wagons shunted aside in a railway
yard. A number goes straight to the output. An operator first sends to the output every waiting operator that
binds more tightly, or as tightly and is left-associative, and then waits itself. An opening parenthesis waits
like an operator that nothing passes; a closing one sends out everything back to it. At the end the stack empties
into the output.</p>
<p>For <code>3 + 4 * 2</code>, the output starts with $3$, and the plus waits. $4$ goes out. The times binds more
tightly than the plus, so it sends nothing out and waits on top of it. $2$ goes out, and then the stack empties from
the top: <code>3 4 2 * +</code>. For the longer example the output is <code>3 4 2 * 1 5 - 2 3 ^ ^ / +</code>: when the second <code>^</code>
arrives the first one stays, because <code>^</code> is right-associative, so the second ends up applied first.</p>
<p>Evaluating postfix needs one more stack: push numbers, and let each operator replace the top two with its
result. The same pass checks the input, since an operator with too few operands, or a parenthesis without a
partner, shows up at once.</p>

<h3 id="pratt-parsing">Pratt Parsing</h3>
<p>Pratt's method builds the tree by recursion. Each binary operator has a <em>left binding power</em>, how strongly
it pulls the operand on its left, and a <em>right binding power</em> for the operand on its right; here $1, 2$ for
<code>+</code> and <code>-</code>, $3, 4$ for <code>*</code> and <code>/</code>, and $8, 7$ for <code>^</code>. A call <code>parse(min)</code> reads one operand,
a number, a parenthesised expression or a negation, and then keeps extending it: while the next operator's left
power is at least <code>min</code>, it takes the operator and parses the right operand with
<code>parse(right power)</code>.</p>
<p>Making the right power one more than the left gives left associativity, since
the next equal operator then fails the test and is taken by the caller; making it one less, as for <code>^</code>,
lets the recursion take it, and the operator associates to the right. Negation parses its operand with power
$5$, between <code>*</code> and <code>^</code>. The demo's code built $4{,}000$ random trees, printed each with only the
parentheses the rules require and a few spare ones, and both parsers rebuilt exactly the same tree every time;
seven kinds of malformed input, such as <code>(1 + 2</code> or <code>1 2</code>, were rejected by both.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shunting_yard(tokens) {
  out <- []; ops <- []
  for tok in tokens {
    if tok is a number: append tok to out
    else if tok is "(" or a prefix operator: push tok onto ops
    else if tok is ")" {
      while top(ops) != "(": append pop(ops) to out    # error if ops runs out
      pop(ops)
    } else {                                           # a binary operator
      while ops not empty and top(ops) != "(" and
            (prec(top(ops)) > prec(tok) or (prec(top(ops)) = prec(tok) and tok is left-associative)):
        append pop(ops) to out
      push tok onto ops
    }
  }
  while ops not empty: append pop(ops) to out          # error on a "("
  return out                                           # postfix
}

parse(min) {                                           # Pratt
  tok <- next token
  if tok is a number: left <- tok
  else if tok is "(": left <- parse(0); expect ")"
  else if tok is "-": left <- negate(parse(5))
  while the next token is a binary operator op with left_power(op) >= min {
    take op
    left <- node(op, left, parse(right_power(op)))
  }
  return left
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type an expression to see the shunting-yard's output list and operator stack after each token, the postfix
result, the tree from Pratt's parser, and the value.</p>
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
  <p><input id="epin" type="text" size="34" value="3 + 4 * 2 / (1 - 5) ^ 2 ^ 3" oninput="epRun()"/>
  <button onClick="document.getElementById('epin').value='-2 ^ 2 - 2 - 3 * -(4 + 1)'; epRun()">Example</button></p>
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
