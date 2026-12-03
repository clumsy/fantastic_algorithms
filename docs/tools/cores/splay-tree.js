// BEGIN core
// Splay tree (Sleator and Tarjan): every access rotates the accessed key to
// the root with zig, zig-zig and zig-zag steps. Amortised O(log n), and
// recently or frequently used keys stay near the top.
class SplayNode { constructor(key) { this.key = key; this.left = null; this.right = null; } }

class SplayTree {
    constructor() { this.root = null; this.rotations = 0; }

    rotateRight(x) { const y = x.left; x.left = y.right; y.right = x; this.rotations++; return y; }
    rotateLeft(x) { const y = x.right; x.right = y.left; y.left = x; this.rotations++; return y; }

    // bring key (or the last node on its search path) to the root of t
    splay(t, key) {
        if (!t || t.key === key) return t;
        if (key < t.key) {
            if (!t.left) return t;
            if (key < t.left.key) {                         // zig-zig: rotate the grandparent first
                t.left.left = this.splay(t.left.left, key);
                t = this.rotateRight(t);
            } else if (key > t.left.key) {                  // zig-zag
                t.left.right = this.splay(t.left.right, key);
                if (t.left.right) t.left = this.rotateLeft(t.left);
            }
            return t.left ? this.rotateRight(t) : t;
        }
        if (!t.right) return t;
        if (key > t.right.key) {
            t.right.right = this.splay(t.right.right, key);
            t = this.rotateLeft(t);
        } else if (key < t.right.key) {
            t.right.left = this.splay(t.right.left, key);
            if (t.right.left) t.right = this.rotateRight(t.right);
        }
        return t.right ? this.rotateLeft(t) : t;
    }

    has(key) { this.root = this.splay(this.root, key); return !!this.root && this.root.key === key; }

    insert(key) {
        if (!this.root) { this.root = new SplayNode(key); return true; }
        this.root = this.splay(this.root, key);
        if (this.root.key === key) return false;
        const n = new SplayNode(key);
        if (key < this.root.key) { n.right = this.root; n.left = this.root.left; this.root.left = null; }
        else { n.left = this.root; n.right = this.root.right; this.root.right = null; }
        this.root = n;
        return true;
    }

    delete(key) {
        if (!this.has(key)) return false;
        const { left, right } = this.root;
        if (!left) this.root = right;
        else { this.root = this.splay(left, key); this.root.right = right; }   // max of left comes up with no right child
        return true;
    }

    keys() { const out = []; const go = t => { if (t) { go(t.left); out.push(t.key); go(t.right); } }; go(this.root); return out; }
    depthOf(key) { let d = 0, t = this.root; while (t && t.key !== key) { t = key < t.key ? t.left : t.right; d++; } return t ? d : -1; }
}
// END core
