'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: keep the multiset of edges and search the graph for every query
    const brute = (n, ops) => {
        const E = new Map(), out = [], key = (u, v) => (u < v ? u + ',' + v : v + ',' + u);
        const comp = () => { const adj = Array.from({ length: n }, () => []); for (const [k, c] of E) if (c > 0) { const [u, v] = k.split(',').map(Number); adj[u].push(v); adj[v].push(u); } const id = new Array(n).fill(-1); let m = 0; for (let s = 0; s < n; s++) if (id[s] < 0) { const st = [s]; id[s] = m; while (st.length) { const x = st.pop(); for (const y of adj[x]) if (id[y] < 0) { id[y] = m; st.push(y); } } m++; } return { id, m }; };
        for (const op of ops) {
            if (op[0] === 'add') E.set(key(op[1], op[2]), (E.get(key(op[1], op[2])) || 0) + 1);
            else if (op[0] === 'remove') { const k = key(op[1], op[2]); if (E.get(k) > 0) E.set(k, E.get(k) - 1); }
            else if (op[0] === 'query') { const { id } = comp(); out.push(id[op[1]] === id[op[2]]); }
            else out.push(comp().m);
        }
        return out;
    };
    let queries = 0;
    for (let t = 0; t < 600; t++) {
        const n = 1 + R(8), ops = [], live = [];
        for (let i = 0; i < 40; i++) {
            const r = R(10);
            if (r < 4) { const u = R(n), v = R(n); if (u !== v) { ops.push(['add', u, v]); live.push([u, v]); } }
            else if (r < 6 && live.length) { const j = R(live.length), [u, v] = live.splice(j, 1)[0]; ops.push(R(2) ? ['remove', u, v] : ['remove', v, u]); }   // either order of the ends
            else if (r < 9) ops.push(['query', R(n), R(n)]);
            else ops.push(['count']);
        }
        const got = C.offlineConnectivity(n, ops), want = brute(n, ops);
        ok(JSON.stringify(got) === JSON.stringify(want), 'answers ' + JSON.stringify(ops));
        queries += got.length;
    }
    const D = new C.RollbackDSU(5); D.union(0, 1); const s = D.snapshot(); D.union(1, 2); D.union(3, 4); ok(D.components === 2, 'unions'); D.rollback(s); ok(D.components === 4 && D.find(2) === 2, 'rollback');
    // a large run
    const n = 10000, ops = [], live = [];
    for (let i = 0; i < 200000; i++) {
        const r = R(3);
        if (r === 0 || !live.length) { const u = R(n), v = R(n); if (u !== v) { ops.push(['add', u, v]); live.push([u, v]); } }
        else if (r === 1) { const j = R(live.length); const [u, v] = live[j]; live[j] = live[live.length - 1]; live.pop(); ops.push(['remove', u, v]); }
        else ops.push(['query', R(n), R(n)]);
    }
    const t0 = Date.now(), A = C.offlineConnectivity(n, ops), ms = Date.now() - t0;
    {
    // the post's calendar: yes, no, yes
    ok(C.offlineConnectivity(4, [['add', 1, 2], ['add', 2, 3], ['query', 1, 3], ['remove', 1, 2], ['query', 1, 3], ['add', 1, 3], ['query', 1, 3]]).map(v => v ? 'yes' : 'no').join() === 'yes,no,yes', 'calendar');
    }
    return '600 random sequences of additions, removals and queries match a search after every change (' + queries + ' answers); 200,000 operations on 10,000 vertices, ' + A.length + ' queries, in ' + ms + ' ms';
};
