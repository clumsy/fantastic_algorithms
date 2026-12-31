'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: every choice of one incoming edge per non-root vertex that reaches the root without a cycle
    const brute = (n, E, root) => {
        const into = Array.from({ length: n }, () => []);
        E.forEach(([u, v, w], i) => { if (u !== v && v !== root) into[v].push(i); });
        let best = null;
        const pick = new Array(n).fill(-1);
        const go = v => {
            if (v === n) {
                for (let s = 0; s < n; s++) { let x = s, steps = 0; while (x !== root && steps <= n) { x = E[pick[x]][0]; steps++; } if (x !== root) return; }
                const w = pick.reduce((a, i, v2) => a + (v2 === root ? 0 : E[i][2]), 0);
                if (best === null || w < best) best = w;
                return;
            }
            if (v === root) return go(v + 1);
            for (const i of into[v]) { pick[v] = i; go(v + 1); }
        };
        go(0);
        return best;
    };
    let solved = 0, none = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(6), m = R(3 * n * n / 2 + 1), E = Array.from({ length: m }, () => [R(n), R(n), R(20) - 3]);
        const root = R(n), got = C.arborescence(n, E, root), want = brute(n, E, root);
        ok((got === null) === (want === null), 'reachability');
        if (!got) { none++; continue; }
        ok(got.weight === want, 'weight ' + got.weight + ' vs ' + want + ' ' + JSON.stringify([n, E, root]));
        // the chosen edges: one into every non-root vertex, and all reach the root
        const par = new Array(n).fill(-1); got.chosen.forEach(i => { ok(par[E[i][1]] === -1 && E[i][1] !== root, 'one edge in'); par[E[i][1]] = E[i][0]; });
        for (let s = 0; s < n; s++) { let x = s, k = 0; while (x !== root && k++ <= n) x = par[x]; ok(x === root, 'reaches the root'); }
        solved++;
    }
    // a larger graph: n = 2000, 20000 edges
    const n = 2000, E = []; for (let v = 1; v < n; v++) E.push([R(v), v, 50 + R(50)]); for (let i = 0; i < 18000; i++) E.push([R(n), R(n), R(100)]);
    const t0 = Date.now(), A = C.arborescence(n, E, 0), ms = Date.now() - t0;
    ok(A && A.chosen.length === n - 1, 'big');
    return solved + ' random graphs match brute force over all choices of incoming edges (' + none + ' with an unreachable vertex); 2,000 vertices and ' + E.length + ' edges in ' + ms + ' ms';
    {
    // the post's villages S, A, B, C, D: the plan for 17, and 12 if everyone could take the cheapest
    const water = [[0, 1, 4], [0, 2, 9], [0, 3, 8], [1, 2, 6], [2, 3, 2], [3, 2, 1], [3, 4, 5], [1, 4, 7], [4, 1, 9]], best = C.arborescence(5, water, 0);
    ok(best.weight === 17 && best.chosen.map(i => 'SABCD'[water[i][0]] + 'SABCD'[water[i][1]]).sort().join() === 'AB,BC,CD,SA', 'villages ' + JSON.stringify(best));
    ok([1, 2, 3, 4].reduce((s, v) => s + Math.min(...water.filter(e => e[1] === v).map(e => e[2])), 0) === 12, 'everyone the cheapest');
    }
};
