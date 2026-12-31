'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const shape = t => t ? '(' + shape(t.left) + t.key + shape(t.right) + ')' : '.';
    const inorder = (t, o = []) => { if (t) { inorder(t.left, o); o.push(t.key); inorder(t.right, o); } return o; };
    const preorder = (t, o = []) => { if (t) { o.push(t.key); preorder(t.left, o); preorder(t.right, o); } return o; };
    for (let t = 0; t < 400; t++) {
        const keys = [...new Set(Array.from({ length: R(40) }, () => R(100)))], root = C.bstFromKeys(keys), before = shape(root);
        const a = [], st = { steps: 0 }; C.morrisInorder(root, n => a.push(n.key), st);
        ok(a.join() === inorder(root).join() && shape(root) === before, 'in order, tree restored');
        ok(st.steps <= 2 * keys.length, 'predecessor searches are linear in total: each edge walked at most twice');
        const b = []; C.morrisPreorder(root, n => b.push(n.key));
        ok(b.join() === preorder(root).join() && shape(root) === before, 'preorder');
        const fr = C.morrisSteps(root), last = fr[fr.length - 1];
        ok(last.out.join() === a.join() && shape(root) === before && fr.every(f => f.threads.length <= keys.length), 'steps');
    }
    // a path of a million nodes: recursion would overflow the stack, Morris needs none
    const n = 1e6; let root = null;
    for (let k = 1; k <= n; k++) root = { key: k, left: root, right: null };   // each new key is the parent of the last
    let c = 0, prev = -1, sorted = true; C.morrisInorder(root, x => { c++; if (x.key < prev) sorted = false; prev = x.key; });
    ok(c === n && sorted, 'deep path');
    {
    // the post's five chambers: the ropes in order, and what is visited
    const cave = C.bstFromKeys([4, 2, 5, 1, 3]), fr = C.morrisSteps(cave);
    ok(JSON.stringify(fr.map(f => f.threads.map(t => t.join('-')).join()).filter((x, i, a) => x !== a[i - 1])) === '["","3-4","3-4,1-2","3-4",""]' && fr[fr.length - 1].out.join('') === '12345', 'five chambers');
    }
    return 'a left-leaning path of 1,000,000 nodes walked in order with no stack';
};
