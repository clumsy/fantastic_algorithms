'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // random trees, printed with only the parentheses precedence and associativity need (plus a few spare ones);
    // both parsers must give back exactly the same tree
    const prec = t => typeof t === 'number' ? 9 : t[0] === 'neg' ? 3 : C.OPS[t[0]].prec;
    const isNeg = t => typeof t !== 'number' && t[0] === 'neg';
    const print = t => {
        if (typeof t === 'number') return String(t);
        const wrap = (s, need) => need || R(8) === 0 ? '(' + s + ')' : s;
        if (t[0] === 'neg') return '-' + wrap(print(t[1]), prec(t[1]) < 4 && !isNeg(t[1]));   // -2^2 is -(2^2)
        const o = C.OPS[t[0]], p = o.prec, lp = prec(t[1]), rp = prec(t[2]);
        const needL = lp < p || (lp === p && o.right) || (t[0] === '^' && isNeg(t[1]));      // (-2)^2
        const needR = rp < p || (rp === p && !o.right);
        return wrap(print(t[1]), needL) + ' ' + t[0] + ' ' + wrap(print(t[2]), needR);
    };
    const gen = d => {
        if (d === 0 || R(4) === 0) return R(10);
        if (R(6) === 0) return ['neg', gen(d - 1)];
        return ['+-*/^'[R(5)], gen(d - 1), gen(d - 1)];
    };
    let n = 0;
    for (let t = 0; t < 4000; t++) {
        const tree = gen(1 + R(5)), s = print(tree), toks = C.tokenize(s);
        const a = C.postfixToTree(C.shuntingYard(toks)), b = C.prattParse(toks);
        ok(C.treeString(a) === C.treeString(tree), 'shunting-yard on ' + s + ': ' + C.treeString(a) + ' vs ' + C.treeString(tree));
        ok(C.treeString(b) === C.treeString(tree), 'Pratt on ' + s + ': ' + C.treeString(b) + ' vs ' + C.treeString(tree));
        n++;
    }
    const ex = '3 + 4 * 2 / (1 - 5) ^ 2 ^ 3';
    ok(C.shuntingYard(C.tokenize(ex)).map(C.show).join(' ') === '3 4 2 * 1 5 - 2 3 ^ ^ / +', 'the classic example');
    ok(C.evaluate(C.prattParse(C.tokenize(ex))) === 3 + 8 / 65536, 'its value');
    ok(C.evaluate(C.prattParse(C.tokenize('-2^2'))) === -4 && C.evaluate(C.prattParse(C.tokenize('2^-1'))) === 0.5 && C.evaluate(C.prattParse(C.tokenize('2 - 3 - 4'))) === -5 && C.evaluate(C.prattParse(C.tokenize('-2*3'))) === -6, 'conventions');
    let errs = 0;
    for (const bad of ['(1 + 2', '1 + 2)', '1 +', '* 2', '1 2', '()', '']) {
        for (const f of [tk => C.postfixToTree(C.shuntingYard(tk)), tk => C.prattParse(tk)]) {
            let threw = false; try { f(C.tokenize(bad)); } catch (e) { threw = true; } ok(threw, 'rejects ' + JSON.stringify(bad)); errs++;
        }
    }
    return n + ' random expressions with minimal parentheses: both parsers rebuild the exact tree; ' + errs / 2 + ' malformed inputs rejected by both';
    {
    // the post's formulas: the outputs of the shunting yard and the results
    const yard = s => C.shuntingYard(C.tokenize(s)).map(C.show).join(' '), worth = s => C.evaluate(C.prattParse(C.tokenize(s)));
    ok(yard('3 + 4 * 2') === '3 4 2 * +' && yard('(3 + 4) * 2') === '3 4 + 2 *', 'outputs ' + yard('3 + 4 * 2'));
    ok(['3 + 4 * 2', '(3 + 4) * 2', '8 - 3 - 2', '2 ^ 3 ^ 2', '-2 ^ 2'].map(worth).join() === '11,14,3,512,-4', 'results');
    }
};
