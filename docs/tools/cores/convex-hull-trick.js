// BEGIN core
// The convex hull trick: a DP of the form dp[i] = min over j < i of (m_j * x_i + c_j)
// asks for the lowest of a set of lines at a point. Keep only the lines on the lower
// envelope. With slopes added in decreasing order the envelope is a stack (each new line
// can only cover the end of it), queried by binary search; a Li Chao tree takes lines
// in any order.
class LineHull {                                  // slopes must arrive in decreasing order
    constructor() { this.m = []; this.c = []; }
    // l2 is useless when l1 and l3 meet at or below it
    bad(m1, c1, m2, c2, m3, c3) { return (c3 - c1) * (m1 - m2) <= (c2 - c1) * (m1 - m3); }
    add(m, c) {
        const M = this.m, C = this.c;
        if (M.length && M[M.length - 1] === m) { if (C[C.length - 1] <= c) return; M.pop(); C.pop(); }
        while (M.length >= 2 && this.bad(M[M.length - 2], C[C.length - 2], M[M.length - 1], C[C.length - 1], m, c)) { M.pop(); C.pop(); }
        M.push(m); C.push(c);
    }
    query(x) {                                    // the lowest value at x, by binary search
        const M = this.m, C = this.c;
        let lo = 0, hi = M.length - 1;
        while (lo < hi) { const mid = (lo + hi) >> 1; if (M[mid] * x + C[mid] >= M[mid + 1] * x + C[mid + 1]) lo = mid + 1; else hi = mid; }
        return M[lo] * x + C[lo];
    }
}

class LiChao {                                    // lines in any order, integer x in [lo, hi]
    constructor(lo, hi) { this.lo = lo; this.hi = hi; this.nodes = [null]; this.L = [0]; this.R = [0]; }
    add(m, c) {
        let line = [m, c], v = 0, lo = this.lo, hi = this.hi;
        if (this.nodes[0] === null) { this.nodes[0] = line; return; }
        for (;;) {
            const mid = Math.floor((lo + hi) / 2), cur = this.nodes[v], f = (l, x) => l[0] * x + l[1];
            if (f(line, mid) < f(cur, mid)) { this.nodes[v] = line; line = cur; }   // the node keeps the winner at mid
            if (lo === hi) return;
            const left = f(line, lo) < f(this.nodes[v], lo);                      // the loser can still win on one side
            if (!left && !(f(line, hi) < f(this.nodes[v], hi))) return;
            const side = left ? this.L : this.R;
            if (left) hi = mid; else lo = mid + 1;
            if (!side[v]) { side[v] = this.nodes.length; this.nodes.push(line); this.L.push(0); this.R.push(0); return; }
            v = side[v];
        }
    }
    query(x) {
        if (this.nodes[0] === null) return Infinity;
        let v = 0, lo = this.lo, hi = this.hi, best = Infinity;
        for (;;) {                                // every node on the path from the root to x
            const l = this.nodes[v]; best = Math.min(best, l[0] * x + l[1]);
            const mid = Math.floor((lo + hi) / 2), next = x <= mid ? this.L[v] : this.R[v];
            if (lo === hi || !next) return best;
            if (x <= mid) hi = mid; else lo = mid + 1;
            v = next;
        }
    }
}

// The frog problem: stones at heights h[0..n-1], jumping from j to i > j costs
// (h_i - h_j)^2 + C. The cheapest route from the first stone to the last.
// dp[i] = h_i^2 + C + min over j < i of (-2 h_j * h_i + dp[j] + h_j^2): lines with slope -2 h_j.
function frogQuadratic(h, C) {
    const n = h.length, dp = new Array(n).fill(Infinity); dp[0] = 0;
    for (let i = 1; i < n; i++) for (let j = 0; j < i; j++) dp[i] = Math.min(dp[i], dp[j] + (h[i] - h[j]) ** 2 + C);
    return dp[n - 1];
}
function frogHull(h, C) {                         // h increasing: slopes -2 h_j decrease
    const n = h.length, H = new LineHull(), dp = new Array(n); dp[0] = 0;
    H.add(-2 * h[0], h[0] * h[0]);
    for (let i = 1; i < n; i++) { dp[i] = H.query(h[i]) + h[i] * h[i] + C; H.add(-2 * h[i], dp[i] + h[i] * h[i]); }
    return dp[n - 1];
}
function frogLiChao(h, C) {                       // h in any order, integers
    const n = h.length, T = new LiChao(Math.min(...h), Math.max(...h)), dp = new Array(n); dp[0] = 0;
    T.add(-2 * h[0], h[0] * h[0]);
    for (let i = 1; i < n; i++) { dp[i] = T.query(h[i]) + h[i] * h[i] + C; T.add(-2 * h[i], dp[i] + h[i] * h[i]); }
    return dp[n - 1];
}
// END core
