// BEGIN core
// Lowest common ancestors in a rooted tree given by parent[] (parent[root] = -1).
// Binary lifting: up[k][v] is the 2^k-th ancestor of v; a query lifts the deeper
// vertex to the other's depth, then lifts both while their ancestors differ. O(log n).
class LCALifting {
    constructor(parent) {
        const n = parent.length;
        this.depth = new Array(n).fill(-1);
        const depthOf = v => {                     // iterative, so long paths don't overflow the stack
            const path = [];
            while (v >= 0 && this.depth[v] < 0) { path.push(v); v = parent[v]; }
            let d = v < 0 ? -1 : this.depth[v];
            for (let i = path.length - 1; i >= 0; i--) this.depth[path[i]] = ++d;
        };
        for (let v = 0; v < n; v++) depthOf(v);
        this.LOG = Math.max(1, Math.ceil(Math.log2(Math.max(2, n))));
        this.up = [parent.map(p => (p < 0 ? -1 : p))];
        for (let k = 1; k <= this.LOG; k++) {
            const prev = this.up[k - 1];
            this.up.push(prev.map(p => (p < 0 ? -1 : prev[p])));
        }
    }
    lca(u, v, trace = null) {
        if (this.depth[u] < this.depth[v]) [u, v] = [v, u];
        for (let k = this.LOG; k >= 0; k--) {      // lift u to v's depth, one power of two at a time
            const a = this.up[k][u];
            if (a >= 0 && this.depth[a] >= this.depth[v]) { if (trace) trace.push(['lift', u, a, k]); u = a; }
        }
        if (u === v) return u;
        for (let k = this.LOG; k >= 0; k--) {      // lift both while they stay apart
            const a = this.up[k][u], b = this.up[k][v];
            if (a !== b) { if (trace) trace.push(['both', u, a, v, b, k]); u = a; v = b; }
        }
        return this.up[0][u];
    }
}

// Range minimum by a sparse table: best[k][i] covers [i, i + 2^k); a query
// takes the better of two overlapping blocks. O(n log n) to build, O(1) per query.
class SparseTable {
    constructor(values, better = (a, b) => a <= b) {
        this.better = better;
        this.t = [values.slice()];
        for (let k = 1; (1 << k) <= values.length; k++) {
            const p = this.t[k - 1], h = 1 << (k - 1), row = [];
            for (let i = 0; i + (1 << k) <= values.length; i++) row.push(better(p[i], p[i + h]) ? p[i] : p[i + h]);
            this.t.push(row);
        }
    }
    query(l, r) {                                  // best of values[l..r], inclusive
        const k = 31 - Math.clz32(r - l + 1), a = this.t[k][l], b = this.t[k][r - (1 << k) + 1];
        return this.better(a, b) ? a : b;
    }
}

// LCA by an Euler tour: write down each vertex whenever the depth-first walk
// passes it; the LCA of u and v is the shallowest vertex between their first visits.
class LCAEuler {
    constructor(parent) {
        const n = parent.length, kids = Array.from({ length: n }, () => []);
        let root = -1;
        parent.forEach((p, v) => { if (p < 0) root = v; else kids[p].push(v); });
        this.tour = []; this.depthAt = []; this.first = new Array(n).fill(-1);
        const stack = [[root, 0, 0]];              // vertex, depth, next child
        while (stack.length) {
            const top = stack[stack.length - 1], [v, d, i] = top;
            if (this.first[v] < 0) this.first[v] = this.tour.length;
            this.tour.push(v); this.depthAt.push(d);
            if (i < kids[v].length) { top[2]++; stack.push([kids[v][i], d + 1, 0]); }
            else stack.pop();
        }
        // pairs [depth, vertex] so the minimum carries its vertex along
        this.rmq = new SparseTable(this.tour.map((v, i) => [this.depthAt[i], v]), (a, b) => a[0] <= b[0]);
    }
    lca(u, v) {
        let a = this.first[u], b = this.first[v];
        if (a > b) [a, b] = [b, a];
        return this.rmq.query(a, b)[1];
    }
}
// END core
