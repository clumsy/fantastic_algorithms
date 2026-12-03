// BEGIN core
// Rope (Boehm, Atkinson and Plass): a string as a binary tree of short leaf
// strings. Each internal node stores the length of its left subtree.
const LEAF = 8;                                   // small leaves so the demo shows structure

class Rope {
    constructor(left, right, text) {
        this.left = left || null; this.right = right || null;
        this.text = text === undefined ? null : text;       // leaves hold text
        this.weight = this.text !== null ? this.text.length : left.length;
        this.length = this.text !== null ? this.text.length : left.length + right.length;
        this.depth = this.text !== null ? 0 : 1 + Math.max(left.depth, right.depth);
    }
    static leaf(s) { return new Rope(null, null, s); }

    static from(s) {                               // balanced tree over LEAF-sized pieces
        if (s.length <= LEAF) return Rope.leaf(s);
        const mid = Math.floor(s.length / 2);
        return new Rope(Rope.from(s.slice(0, mid)), Rope.from(s.slice(mid)));
    }

    static concat(a, b) {
        if (!a || a.length === 0) return b;
        if (!b || b.length === 0) return a;
        if (a.text !== null && b.text !== null && a.length + b.length <= LEAF) return Rope.leaf(a.text + b.text);
        return new Rope(a, b);
    }

    charAt(i) {                                    // walk down using weights: O(depth)
        let n = this;
        while (n.text === null) { if (i < n.weight) n = n.left; else { i -= n.weight; n = n.right; } }
        return n.text[i];
    }

    // split into [0, i) and [i, length)
    split(i) {
        if (this.text !== null) return [Rope.leaf(this.text.slice(0, i)), Rope.leaf(this.text.slice(i))];
        if (i < this.weight) { const [a, b] = this.left.split(i); return [a, Rope.concat(b, this.right)]; }
        if (i > this.weight) { const [a, b] = this.right.split(i - this.weight); return [Rope.concat(this.left, a), b]; }
        return [this.left, this.right];
    }

    insert(i, s) { const [a, b] = this.split(i); return Rope.concat(Rope.concat(a, Rope.from(s)), b).balanced(); }
    remove(i, j) { const [a, bc] = this.split(i); const [, c] = bc.split(j - i); return (Rope.concat(a, c) || Rope.leaf('')).balanced(); }

    leaves(out = []) { if (this.text !== null) { if (this.text) out.push(this.text); } else { this.left.leaves(out); this.right.leaves(out); } return out; }
    toString() { return this.leaves().join(''); }

    // Fibonacci balance: a rope of depth d is balanced if its length is at least F(d + 2)
    isBalanced() { return this.depth <= 1 || this.length >= fib(this.depth + 2); }
    // rebuilding is O(n), but it only happens after the tree has drifted far out of balance
    balanced() { return this.isBalanced() ? this : Rope.from(this.toString()); }
}

function fib(k) { let a = 0, b = 1; while (k-- > 0) [a, b] = [b, a + b]; return a; }
// END core
