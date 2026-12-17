// BEGIN core
// Offline dynamic connectivity: edges are added and removed, and queries ask whether two vertices are connected,
// all known in advance. Every edge is present during an interval of time. Cut the timeline into the O(log q)
// segment-tree nodes covering each interval and walk the tree depth first, adding a node's edges on the way down
// to a union-find without path compression and undoing them on the way back up. At a leaf, the structure holds
// exactly the edges alive at that moment. O(q log q log n) in all.
class RollbackDSU {
    constructor(n) { this.p = Array.from({ length: n }, (_, i) => i); this.size = new Array(n).fill(1); this.hist = []; this.components = n; }
    find(x) { while (this.p[x] !== x) x = this.p[x]; return x; }          // no path compression, so unions can be undone
    union(a, b) {
        a = this.find(a); b = this.find(b);
        if (a === b) { this.hist.push(-1); return false; }
        if (this.size[a] < this.size[b]) [a, b] = [b, a];                     // union by size keeps the trees O(log n) deep
        this.p[b] = a; this.size[a] += this.size[b]; this.hist.push(b); this.components--;
        return true;
    }
    snapshot() { return this.hist.length; }
    rollback(to) {
        while (this.hist.length > to) {
            const b = this.hist.pop(); if (b < 0) continue;
            const a = this.p[b]; this.size[a] -= this.size[b]; this.p[b] = b; this.components++;
        }
    }
}
// ops: ['add', u, v], ['remove', u, v], ['query', u, v] or ['count']; returns the answers to the queries in order
function offlineConnectivity(n, ops) {
    const q = ops.length, open = new Map(), spans = [];
    const key = (u, v) => (u < v ? u + ',' + v : v + ',' + u);
    ops.forEach((op, t) => {
        if (op[0] === 'add') { const k = key(op[1], op[2]); if (!open.has(k)) open.set(k, { t, count: 0 }); open.get(k).count++; }
        else if (op[0] === 'remove') { const k = key(op[1], op[2]), o = open.get(k); if (o && --o.count === 0) { spans.push([o.t, t, op[1], op[2]]); open.delete(k); } }
    });
    for (const [k, o] of open) { const [u, v] = k.split(',').map(Number); spans.push([o.t, q, u, v]); }
    const tree = Array.from({ length: 4 * Math.max(q, 1) }, () => []);
    const place = (node, lo, hi, a, b, e) => {                   // edge e alive during [a, b)
        if (b <= lo || hi <= a) return;
        if (a <= lo && hi <= b) { tree[node].push(e); return; }
        const mid = (lo + hi) >> 1; place(2 * node, lo, mid, a, b, e); place(2 * node + 1, mid, hi, a, b, e);
    };
    for (const [a, b, u, v] of spans) if (a < b) place(1, 0, q, a, b, [u, v]);
    const D = new RollbackDSU(n), out = [];
    const answer = new Array(q);
    const walk = (node, lo, hi) => {
        const snap = D.snapshot();
        for (const [u, v] of tree[node]) D.union(u, v);
        if (hi - lo === 1) {
            const op = ops[lo];
            if (op[0] === 'query') answer[lo] = D.find(op[1]) === D.find(op[2]);
            else if (op[0] === 'count') answer[lo] = D.components;
        } else { const mid = (lo + hi) >> 1; walk(2 * node, lo, mid); walk(2 * node + 1, mid, hi); }
        D.rollback(snap);
    };
    if (q) walk(1, 0, q);
    ops.forEach((op, t) => { if (op[0] === 'query' || op[0] === 'count') out.push(answer[t]); });
    return out;
}
// END core
