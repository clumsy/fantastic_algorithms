'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0, negs = 0, harmed = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(12), E = [], neg = R(4) === 0;
        for (let e = 0; e < R(3 * n); e++) E.push([R(n), R(n), R(20) - (neg ? 6 : 0)]);
        // reference: Bellman-Ford from every vertex, with -infinity where a negative cycle is on the way
        const ref = Array.from({ length: n }, (_, s) => {
            const d = new Array(n).fill(Infinity); d[s] = 0;
            for (let r = 0; r < n - 1; r++) for (const [u, v, w] of E) if (d[u] + w < d[v]) d[v] = d[u] + w;
            const bad = new Uint8Array(n);
            for (let r = 0; r < n; r++) for (const [u, v, w] of E) if (d[u] < Infinity && (d[u] + w < d[v] || bad[u])) { if (d[u] + w < d[v]) d[v] = d[u] + w; bad[v] = 1; }
            return d.map((x, v) => (bad[v] ? -Infinity : x));
        });
        const mi = C.withMinusInfinity(n, E), fw = C.floydWarshall(n, E);
        ok(JSON.stringify(mi) === JSON.stringify(ref), 'all pairs ' + JSON.stringify({ E, ref, mi }));
        ok(fw.negative === ref.some((r, i) => r[i] === -Infinity), 'negative cycle flag');
        if (!fw.negative) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
            const p = C.fwPath(fw.next, i, j);
            if (fw.D[i][j] === Infinity) { ok(p === null, 'no path'); continue; }
            let len = 0; for (let k = 1; k < p.length; k++) len += Math.min(...E.filter(e => e[0] === p[k - 1] && e[1] === p[k]).map(e => e[2]));
            ok(p[0] === i && p[p.length - 1] === j && len === fw.D[i][j], 'reconstructed path');
        } else negs++;
        // the broken loops of the demo: never too short, but often too long
        if (!fw.negative) {
            const b = C.floydWarshallBroken(n, E); let bad = false;
            for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { ok(b.D[i][j] >= fw.D[i][j], 'k innermost is never too short'); bad = bad || b.D[i][j] !== fw.D[i][j]; }
            if (bad) harmed++;
        }
        // closure and widest paths against brute force
        const reach = C.transitiveClosure(n, E);
        for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ok(reach(i, j) === (ref[i][j] !== Infinity), 'closure');
        const B = C.widestPaths(n, E.map(([u, v, w]) => [u, v, Math.abs(w) + 1]));
        for (let s = 0; s < n; s++) {                // widest by trying capacities from the top: reachable using edges >= c
            for (let j = 0; j < n; j++) if (s !== j) {
                let best = 0;
                for (const [, , c0] of E) { const c = Math.abs(c0) + 1; if (c <= best) continue; const seen = new Uint8Array(n), st = [s]; seen[s] = 1; while (st.length) { const u = st.pop(); for (const [a, b, w] of E) if (a === u && Math.abs(w) + 1 >= c && !seen[b]) { seen[b] = 1; st.push(b); } } if (seen[j]) best = c; }
                ok(B[s][j] === best, 'widest ' + s + ' ' + j);
            }
        }
        graphs++;
    }
    ok(harmed > graphs / 30, 'k innermost does harm: ' + harmed);
    // the four towns of the post: all distances, and with k innermost b -> a stays at 7 instead of 5
    const demo = [[0, 1, 3], [1, 2, 2], [2, 3, 1], [3, 0, 2], [0, 3, 7], [1, 0, 8], [2, 0, 5]], right = C.floydWarshall(4, demo).D, wrong = C.floydWarshallBroken(4, demo).D, diff = [];
    right.forEach((r, i) => r.forEach((v, j) => { if (v !== wrong[i][j]) diff.push([i, j, wrong[i][j], v].join(' ')); }));
    ok(diff.join() === '1 0 7 5', 'the demo, broken: ' + diff);
    ok(right.map(r => [...r].join(' ')).join(', ') === '0 3 5 6, 5 0 2 3, 3 6 0 1, 2 5 7 0' && C.fwPath(C.floydWarshall(4, demo).next, 1, 0).join('') === '1230', 'the four towns');
    // speed: 400 vertices dense, and closure on 2,000 vertices with bitsets
    const n = 400, E = []; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j && R(4) === 0) E.push([i, j, 1 + R(100)]);
    let t0 = Date.now(); C.floydWarshall(n, E); const tfw = Date.now() - t0;
    const m = 2000, E2 = []; for (let i = 0; i < 3 * m; i++) E2.push([R(m), R(m), 1]);
    t0 = Date.now(); const rc = C.transitiveClosure(m, E2); const tc = Date.now() - t0;
    return 'all-pairs distances, including -infinity pairs, equal Bellman-Ford from every vertex on ' + graphs + ' random graphs (' + negs + ' with negative cycles); every reconstructed path has the reported length; with k innermost ' + harmed + ' tables had wrong entries; transitive closure and widest paths equal brute force; 400 dense vertices in ' + tfw + ' ms, the closure of a 2,000-vertex graph with bitsets in ' + tc + ' ms';
};
