// BEGIN core
// A binary min-heap in an array: the children of index i are 2i + 1 and 2i + 2 and its parent is (i - 1) >> 1, and
// every parent is at most its children, so the minimum is at index 0. A new item goes at the end and sifts up; the
// root is replaced by the last item, which sifts down. Both walk one root-to-leaf path, at most log2 n levels.
// less(a, b) defines the order, so the same heap serves as a max-heap or orders [key, value] pairs.
class BinaryHeap {
    constructor(less = (a, b) => a < b, items = []) {
        this.less = less; this.a = items.slice(); this.trace = null;   // trace: set to [] to record sift paths
        for (let i = (this.a.length >> 1) - 1; i >= 0; i--) this.down(i);   // Floyd's O(n) heapify, bottom up
    }
    get size() { return this.a.length; }
    peek() { return this.a[0]; }
    push(x) { this.a.push(x); this.up(this.a.length - 1); }
    pop() {
        const a = this.a, top = a[0], last = a.pop();
        if (a.length) { a[0] = last; this.down(0); }
        return top;
    }
    pushPop(x) {                                  // push then pop in one sift: keeps the k largest with a min-heap of size k
        if (!this.a.length || !this.less(this.a[0], x)) return x;
        const top = this.a[0]; this.a[0] = x; this.down(0); return top;
    }
    up(i) {
        const a = this.a, x = a[i];
        if (this.trace) this.trace.push(i);
        while (i > 0) { const p = (i - 1) >> 1; if (!this.less(x, a[p])) break; a[i] = a[p]; i = p; if (this.trace) this.trace.push(i); }
        a[i] = x;
    }
    down(i) {
        const a = this.a, n = a.length, x = a[i];
        if (this.trace) this.trace.push(i);
        for (;;) {
            let c = 2 * i + 1;
            if (c >= n) break;
            if (c + 1 < n && this.less(a[c + 1], a[c])) c++;   // the smaller child
            if (!this.less(a[c], x)) break;
            a[i] = a[c]; i = c;
            if (this.trace) this.trace.push(i);
        }
        a[i] = x;
    }
}
// An indexed heap over items 0..n-1 with numeric keys: pos[v] says where item v sits, so its key can be lowered
// (decrease-key, what Dijkstra's and Prim's algorithms need) or the item removed, in O(log n).
class IndexedHeap {
    constructor(n) { this.h = []; this.pos = new Int32Array(n).fill(-1); this.key = new Float64Array(n); }
    get size() { return this.h.length; }
    has(v) { return this.pos[v] >= 0; }
    swap(i, j) { const h = this.h, t = h[i]; h[i] = h[j]; h[j] = t; this.pos[h[i]] = i; this.pos[h[j]] = j; }
    up(i) { while (i > 0) { const p = (i - 1) >> 1; if (this.key[this.h[p]] <= this.key[this.h[i]]) break; this.swap(i, p); i = p; } }
    down(i) {
        const h = this.h, n = h.length;
        for (;;) {
            let c = 2 * i + 1;
            if (c >= n) break;
            if (c + 1 < n && this.key[h[c + 1]] < this.key[h[c]]) c++;
            if (this.key[h[c]] >= this.key[h[i]]) break;
            this.swap(i, c); i = c;
        }
    }
    insertOrDecrease(v, k) {                      // insert v with key k, or lower its key to k; returns false if k is not lower
        if (this.pos[v] < 0) { this.key[v] = k; this.pos[v] = this.h.length; this.h.push(v); this.up(this.h.length - 1); return true; }
        if (k >= this.key[v]) return false;
        this.key[v] = k; this.up(this.pos[v]); return true;
    }
    popMin() {                                    // [item, key] with the smallest key
        const h = this.h, v = h[0];
        this.swap(0, h.length - 1); h.pop(); this.pos[v] = -1;
        if (h.length) this.down(0);
        return [v, this.key[v]];
    }
    remove(v) {
        const i = this.pos[v], h = this.h;
        if (i < 0) return;
        this.swap(i, h.length - 1); h.pop(); this.pos[v] = -1;
        if (i < h.length) { const u = h[i]; this.up(i); this.down(this.pos[u]); }
    }
}
// heapsort in place: heapify as a max-heap, then swap the root to the end and sift down, n times. O(n log n), O(1)
// extra memory, not stable.
function heapsort(a) {
    const n = a.length;
    const down = (i, m) => {
        const x = a[i];
        for (;;) { let c = 2 * i + 1; if (c >= m) break; if (c + 1 < m && a[c + 1] > a[c]) c++; if (a[c] <= x) break; a[i] = a[c]; i = c; }
        a[i] = x;
    };
    for (let i = (n >> 1) - 1; i >= 0; i--) down(i, n);
    for (let m = n - 1; m > 0; m--) { const t = a[0]; a[0] = a[m]; a[m] = t; down(0, m); }
    return a;
}
// the k largest of a stream in O(n log k): a min-heap holds the best k so far, and its root is the one to beat
function topK(stream, k) {
    const h = new BinaryHeap();
    for (const x of stream) { if (h.size < k) h.push(x); else h.pushPop(x); }
    return h.a.slice().sort((x, y) => y - x);
}
// the number of comparisons Floyd's heapify makes, to compare with n pushes
function heapifyComparisons(a) {
    let c = 0; new BinaryHeap((x, y) => { c++; return x < y; }, a); return c;
}
function pushComparisons(a) {
    let c = 0; const h = new BinaryHeap((x, y) => { c++; return x < y; }); for (const x of a) h.push(x); return c;
}
// END core
