'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const components = (n, E, skipV = -1, skipE = -1) => {   // connected components, ignoring a vertex or an edge
        const p = Array.from({ length: n }, (_, i) => i), f = x => p[x] === x ? x : (p[x] = f(p[x]));
        E.forEach(([u, v], i) => { if (i !== skipE && u !== skipV && v !== skipV) p[f(u)] = f(v); });
        return new Set(Array.from({ length: n }, (_, i) => i).filter(i => i !== skipV).map(f)).size;
    };
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(10), E = [];
        for (let i = 0; i < R(2 * n); i++) { const u = R(n), v = R(n); if (u !== v) E.push([u, v]); }
        const { bridges, cutVertices, components: comps } = C.biconnected(n, E), base = components(n, E);
        const wantB = E.map((_, i) => i).filter(i => components(n, E, -1, i) > base);
        ok(bridges.slice().sort((a, b) => a - b).join() === wantB.join(), 'bridges');
        const wantC = []; for (let v = 0; v < n; v++) if (E.some(([a, b]) => a === v || b === v) && components(n, E, v) > base) wantC.push(v);
        ok(cutVertices.join() === wantC.join(), 'cut vertices ' + cutVertices + ' vs ' + wantC);
        ok(comps.reduce((s, c) => s + c.length, 0) === E.length && new Set(comps.flat()).size === E.length, 'edges partitioned');
        // two edges are in the same component iff they lie on a common simple cycle (or are the same edge):
        // check the weaker, easily brute-forced property that a component with >= 2 edges has no bridge
        for (const c of comps) if (c.length > 1) ok(c.every(e => !bridges.includes(e)), 'bridge inside a component');
        // each component is itself biconnected (connected, and no vertex disconnects it), and components share at most one vertex
        const verts = c => [...new Set(c.flatMap(e => E[e]))];
        for (const c of comps) {
            const V = verts(c), sub = c.map(e => E[e]);
            const conn = skip => { const left = V.filter(x => x !== skip); if (left.length <= 1) return true;
                const seen = new Set([left[0]]), st = [left[0]];
                while (st.length) { const x = st.pop(); for (const [a, b] of sub) for (const [p, q] of [[a, b], [b, a]]) if (p === x && q !== skip && !seen.has(q)) { seen.add(q); st.push(q); } }
                return left.every(x => seen.has(x)); };
            ok(conn(-1), 'component connected');
            if (V.length > 2) for (const x of V) ok(conn(x), 'component has no cut vertex');
        }
        for (let i = 0; i < comps.length; i++) for (let j = i + 1; j < comps.length; j++) {
            const a = new Set(verts(comps[i])), shared = verts(comps[j]).filter(x => a.has(x));
            ok(shared.length <= 1 && shared.every(x => cutVertices.includes(x)), 'components overlap only at cut vertices');
        }
    }
    const n = 100000, E = Array.from({ length: n - 1 }, (_, i) => [i, i + 1]);
    ok(C.biconnected(n, E).bridges.length === n - 1, 'long path without stack overflow');
    {
    // the post's six villages, A to F
    const v = C.biconnected(6, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 5], [5, 3]]);
    ok([...v.bridges].join() === '3' && [...v.cutVertices].sort().join() === '2,3' && v.components.length === 3, 'six villages');
    }
};
