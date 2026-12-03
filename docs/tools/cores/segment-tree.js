// BEGIN core
// Segment tree with lazy propagation: add a value to every element of a range,
// and ask for the sum or the minimum of a range, each in O(log n). Node k covers
// a block of the array; an update that covers a node's whole block stops there
// and leaves a "lazy" note that is pushed to the children only when needed.
class LazySegTree {
    constructor(values) {
        this.n = values.length;
        const size = 4 * Math.max(1, this.n);
        this.sum = new Float64Array(size); this.min = new Float64Array(size); this.lazy = new Float64Array(size);
        if (this.n) this.build(1, 0, this.n - 1, values);
    }
    build(k, lo, hi, a) {
        if (lo === hi) { this.sum[k] = this.min[k] = a[lo]; return; }
        const mid = (lo + hi) >> 1;
        this.build(2 * k, lo, mid, a); this.build(2 * k + 1, mid + 1, hi, a);
        this.pull(k);
    }
    pull(k) { this.sum[k] = this.sum[2 * k] + this.sum[2 * k + 1]; this.min[k] = Math.min(this.min[2 * k], this.min[2 * k + 1]); }
    apply(k, lo, hi, v) { this.sum[k] += v * (hi - lo + 1); this.min[k] += v; this.lazy[k] += v; }
    push(k, lo, hi) {                              // hand the note on to both children
        if (this.lazy[k] === 0) return;
        const mid = (lo + hi) >> 1;
        this.apply(2 * k, lo, mid, this.lazy[k]); this.apply(2 * k + 1, mid + 1, hi, this.lazy[k]);
        this.lazy[k] = 0;
    }
    // add v to a[l..r], inclusive
    add(l, r, v, visit = null, k = 1, lo = 0, hi = this.n - 1) {
        if (r < lo || hi < l) return;
        if (visit) visit(k, lo, hi, l <= lo && hi <= r);
        if (l <= lo && hi <= r) { this.apply(k, lo, hi, v); return; }
        this.push(k, lo, hi);
        const mid = (lo + hi) >> 1;
        this.add(l, r, v, visit, 2 * k, lo, mid); this.add(l, r, v, visit, 2 * k + 1, mid + 1, hi);
        this.pull(k);
    }
    // { sum, min } of a[l..r], inclusive
    query(l, r, visit = null, k = 1, lo = 0, hi = this.n - 1) {
        if (r < lo || hi < l) return { sum: 0, min: Infinity };
        if (visit) visit(k, lo, hi, l <= lo && hi <= r);
        if (l <= lo && hi <= r) return { sum: this.sum[k], min: this.min[k] };
        this.push(k, lo, hi);
        const mid = (lo + hi) >> 1, a = this.query(l, r, visit, 2 * k, lo, mid), b = this.query(l, r, visit, 2 * k + 1, mid + 1, hi);
        return { sum: a.sum + b.sum, min: Math.min(a.min, b.min) };
    }
}
// END core
