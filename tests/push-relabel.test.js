'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // Edmonds-Karp for comparison
    const ek = (n, E, s, t) => {
        const cap = Array.from({ length: n }, () => new Array(n).fill(0)); E.forEach(([u, v, c]) => cap[u][v] += c);
        let f = 0;
        for (;;) {
            const par = new Array(n).fill(-1); par[s] = s; const q = [s];
            for (let i = 0; i < q.length && par[t] < 0; i++) for (let v = 0; v < n; v++) if (par[v] < 0 && cap[q[i]][v] > 0) { par[v] = q[i]; q.push(v); }
            if (par[t] < 0) return f;
            let d = Infinity; for (let v = t; v !== s; v = par[v]) d = Math.min(d, cap[par[v]][v]);
            for (let v = t; v !== s; v = par[v]) { cap[par[v]][v] -= d; cap[v][par[v]] += d; }
            f += d;
        }
    };
    let maxOps = 0;
    for (let t = 0; t < 800; t++) {
        const n = 2 + R(12), m = R(40), E = [];
        for (let i = 0; i < m; i++) { const u = R(n), v = R(n); if (u !== v) E.push([u, v, R(20)]); }
        const s = 0, tt = n - 1, res = C.pushRelabel(n, E, s, tt), want = ek(n, E, s, tt);
        ok(res.value === want, 'max flow ' + res.value + ' vs ' + want + ' ' + JSON.stringify(E));
        // a valid flow: within capacities, conserved at every inner vertex
        ok(res.flow.every((f, i) => f >= 0 && f <= E[i][2]), 'capacities');
        const net = new Array(n).fill(0); E.forEach(([u, v], i) => { net[u] -= res.flow[i]; net[v] += res.flow[i]; });
        ok(net.every((x, v) => v === s || v === tt || x === 0) && net[tt] === want, 'conservation');
        // the cut found has capacity equal to the flow
        ok(res.sourceSide[s] && !res.sourceSide[tt] && E.reduce((a, [u, v, c]) => a + (res.sourceSide[u] && !res.sourceSide[v] ? c : 0), 0) === want, 'min cut');
        maxOps = Math.max(maxOps, res.relabels);
    }
    {
    // the post's single basin: what happens, one after the other
    const story = []; const one = C.pushRelabel(3, [[0, 1, 5], [1, 2, 3]], 0, 2, st => story.push(st.kind === 'push' ? 'run ' + st.amount + ' ' + st.u + st.v : 'raise ' + st.from + '-' + st.h[st.u]));
    ok(one.value === 3 && story.join(', ') === 'run 5 01, raise 0-1, run 3 12, raise 1-4, run 2 10', 'one basin: ' + story.join(', '));
    }
    return 'max flows, flow conservation and minimum cuts match Edmonds-Karp on 800 random networks';
};
