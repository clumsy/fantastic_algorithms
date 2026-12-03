// BEGIN core
// Link-cut trees (Sleator and Tarjan) on vertices 0..n-1: link, cut, connected
// and path sums in O(log n) amortised. Each tree is split into preferred paths,
// each path kept in a splay tree ordered by depth; access(v) makes the path from
// the root to v preferred. "evert" (make v the root) is done with a lazy reversal flag.
class LinkCut {
    constructor(n, values = null) {
        this.ch = Array.from({ length: n }, () => [-1, -1]);
        this.par = new Int32Array(n).fill(-1);            // splay parent, or path-parent pointer
        this.rev = new Uint8Array(n);
        this.val = values ? values.slice() : new Array(n).fill(0);
        this.sum = this.val.slice();
    }
    isRoot(x) { const p = this.par[x]; return p < 0 || (this.ch[p][0] !== x && this.ch[p][1] !== x); }
    pull(x) { const [l, r] = this.ch[x]; this.sum[x] = this.val[x] + (l >= 0 ? this.sum[l] : 0) + (r >= 0 ? this.sum[r] : 0); }
    push(x) {
        if (!this.rev[x]) return;
        const c = this.ch[x]; [c[0], c[1]] = [c[1], c[0]];
        for (const y of c) if (y >= 0) this.rev[y] ^= 1;
        this.rev[x] = 0;
    }
    rotate(x) {
        const p = this.par[x], g = this.par[p], dx = this.ch[p][1] === x ? 1 : 0;
        if (!this.isRoot(p)) this.ch[g][this.ch[g][1] === p ? 1 : 0] = x;
        this.par[x] = g;
        const b = this.ch[x][1 - dx];
        this.ch[p][dx] = b; if (b >= 0) this.par[b] = p;
        this.ch[x][1 - dx] = p; this.par[p] = x;
        this.pull(p); this.pull(x);
    }
    splay(x) {
        const stack = [x];
        for (let y = x; !this.isRoot(y); y = this.par[y]) stack.push(this.par[y]);
        while (stack.length) this.push(stack.pop());       // clear pending reversals top-down
        while (!this.isRoot(x)) {
            const p = this.par[x];
            if (!this.isRoot(p)) {
                const g = this.par[p];
                const zigzig = (this.ch[g][0] === p) === (this.ch[p][0] === x);
                this.rotate(zigzig ? p : x);
            }
            this.rotate(x);
        }
    }
    // make the root-to-x path preferred; x ends at the root of its splay tree
    access(x) {
        let last = -1;
        for (let y = x; y >= 0; y = this.par[y]) { this.splay(y); this.ch[y][1] = last; this.pull(y); last = y; }
        this.splay(x);
    }
    evert(x) { this.access(x); this.rev[x] ^= 1; this.push(x); }          // make x the root of its tree
    findRoot(x) { this.access(x); let y = x; for (;;) { this.push(y); if (this.ch[y][0] < 0) break; y = this.ch[y][0]; } this.splay(y); return y; }
    connected(u, v) { return u === v || this.findRoot(u) === this.findRoot(v); }
    link(u, v) { if (this.connected(u, v)) return false; this.evert(u); this.par[u] = v; return true; }
    cut(u, v) {
        this.evert(u); this.access(v);
        if (this.ch[v][0] !== u || this.ch[u][1] >= 0) return false;   // not an edge
        this.ch[v][0] = -1; this.par[u] = -1; this.pull(v);
        return true;
    }
    pathSum(u, v) { this.evert(u); this.access(v); return this.sum[v]; }
    setValue(x, value) { this.access(x); this.val[x] = value; this.pull(x); }
}
// END core
