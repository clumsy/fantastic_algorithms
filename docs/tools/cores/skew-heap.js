// BEGIN core
// Skew heap (Sleator and Tarjan): a heap-ordered binary tree whose only
// operation is meld; every meld swaps children along its path, and that
// alone keeps the amortised cost O(log n).
class SkewNode { constructor(key) { this.key = key; this.left = null; this.right = null; } }

function meld(a, b, stats = null) {
    if (!a) return b;
    if (!b) return a;
    if (b.key < a.key) [a, b] = [b, a];            // a has the smaller root
    if (stats) stats.steps++;
    const merged = meld(a.right, b, stats);        // merge into the right spine...
    a.right = a.left;                              // ...and swap children, always
    a.left = merged;
    return a;
}

class SkewHeap {
    constructor() { this.root = null; this.size = 0; this.stats = { steps: 0 }; }
    push(key) { this.root = meld(this.root, new SkewNode(key), this.stats); this.size++; }
    peek() { return this.root ? this.root.key : undefined; }
    pop() { const k = this.root.key; this.root = meld(this.root.left, this.root.right, this.stats); this.size--; return k; }
    meldWith(other) { this.root = meld(this.root, other.root, this.stats); this.size += other.size; other.root = null; other.size = 0; }
}
// END core
