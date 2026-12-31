'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's seven keys in order: who is at the top, how many levels, and how many moves; the key in the middle; the thinnest trees
    let seven = null; const st7 = { rotations: 0 }, tops = []; for (let k = 1; k <= 7; k++) { seven = C.avlInsert(seven, k, st7); tops.push(seven.key + '' + seven.h + st7.rotations); }
    ok(tops.join(' ') === '110 120 221 231 232 433 434', 'seven keys ' + tops);
    let mid = null; const st3 = { rotations: 0 }; for (const k of [1, 3, 2]) mid = C.avlInsert(mid, k, st3); ok(mid.key === 2 && st3.rotations === 2, 'the key in the middle');
    const thin = [1, 2]; while (thin[thin.length - 1] <= 1e6) thin.push(thin[thin.length - 1] + thin[thin.length - 2] + 1); ok(thin.slice(2, 7).join() === '4,7,12,20,33' && thin.length - 1 === 28, 'the thinnest trees ' + thin.length);
    const check = t => {                          // returns [height, size, min, max]; checks order, heights, balance, sizes
        if (!t) return [0, 0, Infinity, -Infinity];
        const [hl, sl, minl, maxl] = check(t.left), [hr, sr, minr, maxr] = check(t.right);
        ok(maxl < t.key && t.key < minr, 'search order');
        ok(Math.abs(hl - hr) <= 1, 'balance');
        ok(t.h === 1 + Math.max(hl, hr) && t.size === 1 + sl + sr, 'stored height and size');
        return [t.h, t.size, Math.min(minl, t.key), Math.max(maxr, t.key)];
    };
    let ops = 0, maxRotIns = 0;
    for (let trial = 0; trial < 200; trial++) {
        let t = null; const ref = new Set(), U = 5 + R(200);
        for (let s = 0; s < 400; s++) {
            const k = R(U), st = { rotations: 0 };
            if (R(3)) { const had = ref.has(k); t = C.avlInsert(t, k, st); ref.add(k); if (!had) maxRotIns = Math.max(maxRotIns, st.rotations); }
            else { t = C.avlDelete(t, k, st); ref.delete(k); }
            ok(C.avlHas(t, k) === ref.has(k), 'membership');
            ops++;
        }
        check(t);
        const keys = [...ref].sort((a, b) => a - b);
        ok(JSON.stringify(C.avlKeys(t)) === JSON.stringify(keys), 'in-order is sorted');
        for (let i = 0; i < keys.length; i++) ok(C.avlKth(t, i) === keys[i] && C.avlRank(t, keys[i]) === i, 'kth and rank');
        ok(C.avlRank(t, U + 5) === keys.length && C.avlKth(t, keys.length) === undefined, 'rank past the end');
    }
    ok(maxRotIns <= 2, 'an insertion needs at most one single or double rotation: ' + maxRotIns);
    // sorted insertions: the plain tree is a path, the AVL tree a perfect tree; the height bound 1.44 log2(n + 2)
    const n = 10000;
    let a = null, b = null;
    for (let i = 0; i < n; i++) { a = C.avlInsert(a, i); b = C.bstInsert(b, i); }
    ok(a.h === 14 && C.bstHeight(b) === n, 'sorted: AVL ' + a.h);
    // without rotations, as in the demo: the same keys as a plain search tree, and the same height
    for (let trial = 0; trial < 100; trial++) {
        let t = null, p = null; const ref = new Set(), sorted = trial % 2;
        for (let i = 0; i < 60; i++) { const k = sorted ? i : R(1000); t = C.avlInsert(t, k, { rotations: 0, broken: true }); p = C.bstInsert(p, k); ref.add(k); }
        ok(t.h === C.bstHeight(p) && (!sorted || t.h === 60) && JSON.stringify(C.avlKeys(t)) === JSON.stringify([...ref].sort((x, y) => x - y)), 'broken: a plain search tree');
        for (const k of [...ref].slice(0, 20)) { t = C.avlDelete(t, k, { rotations: 0, broken: true }); ref.delete(k); }
        ok(JSON.stringify(C.avlKeys(t)) === JSON.stringify([...ref].sort((x, y) => x - y)), 'broken: deletions keep the order');
    }
    let worst = 0;
    for (let trial = 0; trial < 50; trial++) {
        let t = null; const m = 1 + R(3000);
        for (let i = 0; i < m; i++) t = C.avlInsert(t, R(1e9));
        ok(t.h < 1.4405 * Math.log2(t.size + 2) - 0.3277, 'height bound');
        worst = Math.max(worst, t.h / Math.log2(t.size + 1));
    }
    // the sparsest AVL trees are Fibonacci trees: height h needs at least F(h + 2) - 1 nodes
    const fib = [0, 1]; for (let i = 2; i < 30; i++) fib.push(fib[i - 1] + fib[i - 2]);
    const minNodes = h => h <= 0 ? 0 : h === 1 ? 1 : 1 + minNodes(h - 1) + minNodes(h - 2);
    for (let h = 0; h < 20; h++) ok(minNodes(h) === fib[h + 2] - 1, 'Fibonacci tree ' + h);
    return 'membership equal to a set over ' + ops + ' random inserts and deletes, with search order, balance, heights, sizes, k-th and rank checked; at most ' + maxRotIns + ' rotations per insertion; 10,000 sorted keys give height ' + a.h + ' against 10,000 for a plain search tree; random trees stay under 1.44 log2(n + 2), at most ' + worst.toFixed(2) + ' log2(n + 1)';
};
