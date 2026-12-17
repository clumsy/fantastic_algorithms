// BEGIN core
// Parsing arithmetic with precedence and associativity: + - (left, lowest), * / (left), unary minus, ^ (right,
// highest). Dijkstra's shunting-yard turns the tokens into postfix (reverse Polish) with one operator stack;
// Pratt's top-down operator precedence builds the tree by recursion on binding powers. Both are linear.
const OPS = {                                      // binary operators: precedence and associativity
    '+': { prec: 1, right: false }, '-': { prec: 1, right: false },
    '*': { prec: 2, right: false }, '/': { prec: 2, right: false },
    '^': { prec: 4, right: true },
};
const NEG_PREC = 3;                                // unary minus: below ^ (-2^2 = -4), above * (-2*3 = (-2)*3)

function tokenize(s) {                             // numbers, operators and parentheses; marks unary minus as 'neg'
    const out = [], re = /\s*(?:(\d+(?:\.\d+)?)|(.))/gy;
    let m;
    while (re.lastIndex < s.length && (m = re.exec(s))) {
        if (m[1] !== undefined) { out.push({ t: 'num', v: Number(m[1]) }); continue; }
        const c = m[2];
        if (c.trim() === '') continue;
        if (!'+-*/^()'.includes(c)) throw new Error('unexpected ' + JSON.stringify(c));
        const prev = out[out.length - 1];
        const operand = !prev || prev.t === 'op' || prev.t === 'neg' || prev.t === '(';   // an operand is expected
        if (c === '-' && operand) out.push({ t: 'neg' });
        else if (c === '(' || c === ')') out.push({ t: c });
        else out.push({ t: 'op', v: c });
    }
    return out;
}

function shuntingYard(tokens, steps = null) {      // tokens -> postfix list
    const out = [], stack = [];
    const note = tok => steps && steps.push({ tok, out: out.map(show).join(' '), stack: stack.map(show).join(' ') });
    for (const tok of tokens) {
        if (tok.t === 'num') out.push(tok);
        else if (tok.t === 'neg' || tok.t === '(') stack.push(tok);       // a prefix operator pops nothing
        else if (tok.t === 'op') {
            const o = OPS[tok.v];
            while (stack.length) {
                const top = stack[stack.length - 1];
                if (top.t === '(') break;
                const p = top.t === 'neg' ? NEG_PREC : OPS[top.v].prec;
                if (p > o.prec || (p === o.prec && !o.right)) out.push(stack.pop()); else break;
            }
            stack.push(tok);
        } else {                                   // ')': pop back to the matching '('
            while (stack.length && stack[stack.length - 1].t !== '(') out.push(stack.pop());
            if (!stack.length) throw new Error('unmatched )');
            stack.pop();
        }
        note(tok);
    }
    while (stack.length) { const top = stack.pop(); if (top.t === '(') throw new Error('unmatched ('); out.push(top); }
    note(null);
    return out;
}
function show(tok) { return tok.t === 'num' ? String(tok.v) : tok.t === 'neg' ? 'neg' : tok.t === 'op' ? tok.v : tok.t; }

function postfixToTree(post) {                     // evaluate the postfix list into a tree, checking operand counts
    const st = [];
    for (const tok of post) {
        if (tok.t === 'num') st.push(tok.v);
        else if (tok.t === 'neg') { if (st.length < 1) throw new Error('missing operand'); st.push(['neg', st.pop()]); }
        else { if (st.length < 2) throw new Error('missing operand'); const b = st.pop(), a = st.pop(); st.push([tok.v, a, b]); }
    }
    if (st.length !== 1) throw new Error(st.length ? 'missing operator' : 'empty');
    return st[0];
}

// Pratt: each binary operator has a left and a right binding power; parse(minBp) keeps extending its left side
// while the next operator binds more tightly than minBp. Right associativity is a right power below the left one.
const BP = { '+': [1, 2], '-': [1, 2], '*': [3, 4], '/': [3, 4], '^': [8, 7] };
const NEG_BP = 5;
function prattParse(tokens) {
    let i = 0;
    const parse = minBp => {
        const tok = tokens[i++];
        let left;
        if (!tok) throw new Error('missing operand');
        if (tok.t === 'num') left = tok.v;
        else if (tok.t === 'neg') left = ['neg', parse(NEG_BP)];
        else if (tok.t === '(') { left = parse(0); if (!tokens[i] || tokens[i++].t !== ')') throw new Error('unmatched ('); }
        else throw new Error('missing operand');
        for (;;) {
            const op = tokens[i];
            if (!op || op.t === ')') break;
            if (op.t !== 'op') throw new Error('missing operator');
            const [lbp, rbp] = BP[op.v];
            if (lbp < minBp) break;
            i++;
            left = [op.v, left, parse(rbp)];
        }
        return left;
    };
    const tree = parse(0);
    if (i < tokens.length) throw new Error(tokens[i].t === ')' ? 'unmatched )' : 'missing operator');
    return tree;
}

function evaluate(tree) {
    if (typeof tree === 'number') return tree;
    if (tree[0] === 'neg') return -evaluate(tree[1]);
    const a = evaluate(tree[1]), b = evaluate(tree[2]);
    return tree[0] === '+' ? a + b : tree[0] === '-' ? a - b : tree[0] === '*' ? a * b : tree[0] === '/' ? a / b : a ** b;
}
function treeString(tree) {                        // fully parenthesised
    if (typeof tree === 'number') return String(tree);
    if (tree[0] === 'neg') return '(-' + treeString(tree[1]) + ')';
    return '(' + treeString(tree[1]) + ' ' + tree[0] + ' ' + treeString(tree[2]) + ')';
}
// END core
