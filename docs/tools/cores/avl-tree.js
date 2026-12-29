// BEGIN core
// An AVL tree: a binary search tree in which the two subtrees of every node differ in height by at most one.
// Nodes are { key, left, right, h, size }; null is the empty tree, of height 0. Insert and delete go down as in a
// plain search tree and, on the way back up, fix any node whose balance (left height - right height) reached +-2
// with one or two rotations. size makes rank and k-th smallest O(log n) as well.
const avlH = t => t ? t.h : 0;
const avlSize = t => t ? t.size : 0;
function avlFix(t) { t.h = 1 + Math.max(avlH(t.left), avlH(t.right)); t.size = 1 + avlSize(t.left) + avlSize(t.right); return t; }
function rotateRight(t, stats) {                 // the left child y comes up; t becomes y's right child
    const y = t.left; t.left = y.right; y.right = t;
    if (stats) stats.rotations++;
    avlFix(t); return avlFix(y);
}
function rotateLeft(t, stats) {
    const y = t.right; t.right = y.left; y.left = t;
    if (stats) stats.rotations++;
    avlFix(t); return avlFix(y);
}
function avlBalance(t, stats) {                  // t's subtrees are AVL trees whose heights differ by at most 2
    avlFix(t);
    if (stats && stats.broken) return t;         // for the demo: without rotations it is a plain search tree
    const b = avlH(t.left) - avlH(t.right);
    if (b > 1) {                                  // left-heavy; a left-right shape needs a rotation of the child first
        if (avlH(t.left.left) < avlH(t.left.right)) t.left = rotateLeft(t.left, stats);
        return rotateRight(t, stats);
    }
    if (b < -1) {
        if (avlH(t.right.right) < avlH(t.right.left)) t.right = rotateRight(t.right, stats);
        return rotateLeft(t, stats);
    }
    return t;
}
function avlInsert(t, key, stats) {              // a set: inserting a present key changes nothing
    if (!t) return { key, left: null, right: null, h: 1, size: 1 };
    if (key < t.key) t.left = avlInsert(t.left, key, stats);
    else if (key > t.key) t.right = avlInsert(t.right, key, stats);
    else return t;
    return avlBalance(t, stats);
}
function avlRemoveMin(t, out, stats) {           // unlink the smallest node, returned in out.node
    if (!t.left) { out.node = t; return t.right; }
    t.left = avlRemoveMin(t.left, out, stats);
    return avlBalance(t, stats);
}
function avlDelete(t, key, stats) {
    if (!t) return null;
    if (key < t.key) t.left = avlDelete(t.left, key, stats);
    else if (key > t.key) t.right = avlDelete(t.right, key, stats);
    else {
        if (!t.left || !t.right) return t.left || t.right;
        const out = {}; const r = avlRemoveMin(t.right, out, stats);   // the successor takes t's place
        out.node.left = t.left; out.node.right = r; t = out.node;
    }
    return avlBalance(t, stats);
}
function avlHas(t, key) { while (t) { if (key === t.key) return true; t = key < t.key ? t.left : t.right; } return false; }
function avlKth(t, k) {                          // the k-th smallest key, k from 0
    while (t) {
        const l = avlSize(t.left);
        if (k < l) t = t.left; else if (k === l) return t.key; else { k -= l + 1; t = t.right; }
    }
    return undefined;
}
function avlRank(t, key) {                       // the number of keys smaller than key
    let r = 0;
    while (t) { if (key <= t.key) t = t.left; else { r += avlSize(t.left) + 1; t = t.right; } }
    return r;
}
function avlKeys(t, out = []) { if (t) { avlKeys(t.left, out); out.push(t.key); avlKeys(t.right, out); } return out; }
// the same insertions into a plain search tree, to compare heights
function bstInsert(t, key) {
    if (!t) return { key, left: null, right: null };
    let p = t;
    for (;;) {
        if (key === p.key) return t;
        const side = key < p.key ? 'left' : 'right';
        if (!p[side]) { p[side] = { key, left: null, right: null }; return t; }
        p = p[side];
    }
}
function bstHeight(t) {                          // iterative, since a plain tree can be a path
    let best = 0; const st = t ? [[t, 1]] : [];
    while (st.length) { const [n, d] = st.pop(); best = Math.max(best, d); if (n.left) st.push([n.left, d + 1]); if (n.right) st.push([n.right, d + 1]); }
    return best;
}
// END core
