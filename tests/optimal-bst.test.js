'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's three words, and four that are wanted nearly equally often
    ok(C.optimalBST([10, 1, 1]).cost === 15 && C.optimalBST([5, 4, 4, 4]).cost === 34 && 17 + C.optimalBST([4, 4, 4]).cost === 37 && C.optimalBST([10, 12, 8, 6, 4, 14, 22, 9]).cost === 205, 'three words');
    const inorder = (t, o = []) => { if (t) { inorder(t.left, o); o.push(t.k); inorder(t.right, o); } return o; };
    for (let t = 0; t < 300; t++) {
        const n = R(25), w = Array.from({ length: n }, () => (t % 3 ? R(30) : R(3)));
        const a = C.optimalBSTNaive(w), b = C.optimalBST(w);
        ok(a.cost === b.cost, 'Knuth agrees with the naive table ' + a.cost + ' ' + b.cost);
        const tree = C.buildTree(b.root, 0, n);
        ok(inorder(tree).join() === Array.from({ length: n }, (_, i) => i).join() && C.treeCost(tree, w) === b.cost, 'tree');
    }
    // brute force over all shapes for tiny n
    const all = (i, j) => { if (i >= j) return [null]; const out = []; for (let r = i; r < j; r++) for (const L of all(i, r)) for (const Rr of all(r + 1, j)) out.push({ k: r, left: L, right: Rr }); return out; };
    for (let t = 0; t < 100; t++) { const n = 1 + R(7), w = Array.from({ length: n }, () => R(20)); ok(C.optimalBST(w).cost === Math.min(...all(0, n).map(tr => C.treeCost(tr, w))), 'brute force'); }
    const n = 1000, w = Array.from({ length: n }, () => 1 + R(1000)), s1 = { tries: 0 };
    C.optimalBST(w, s1);
    return 'n = 1000: Knuth tried ' + (s1.tries / (n * n)).toFixed(2) + ' n^2 roots, the naive table n^3/6 = ' + (n ** 3 / 6).toExponential(1);
};
