'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // Ann, Bob and Cem
    const chat = C.runClocks(3, [{ p: 0, kind: 'send', msg: 0 }, { p: 1, kind: 'recv', msg: 0 }, { p: 1, kind: 'send', msg: 1 }, { p: 2, kind: 'local' }, { p: 2, kind: 'recv', msg: 1 }]);
    ok(chat.map(e => e.vec.join('')).join() === '100,110,120,001,122' && chat.map(e => e.lam).join() === '1,2,3,1,4' && C.compareVec(chat[2].vec, chat[3].vec) === 'concurrent' && C.compareVec(chat[0].vec, chat[2].vec) === 'before', 'three friends ' + JSON.stringify(chat));
    const r = rng(4);
    let pairs = 0, conc = 0, lamportFalse = 0;
    for (let t = 0; t < 300; t++) {
        const n = 2 + Math.floor(r() * 4), events = C.runClocks(n, C.randomRun(n, 5 + Math.floor(r() * 40), r)), hb = C.happenedBefore(events);
        for (const a of events) for (const b of events) {
            if (a === b) continue;
            const before = hb[a.id].has(b.id), after = hb[b.id].has(a.id), c = C.compareVec(a.vec, b.vec);
            ok((c === 'before') === before && (c === 'after') === after && (c === 'concurrent') === (!before && !after), 'vector clocks ' + [a.id, b.id, c, before, after]);
            if (before) ok(a.lam < b.lam, 'Lamport respects happened-before');
            if (!before && !after && a.id < b.id) { conc++; if (a.lam !== b.lam) lamportFalse++; }
            pairs++;
        }
    }
    ok(conc > 1000 && lamportFalse > 0, 'concurrent pairs');
    // causal delivery: messages from 3 senders, where each send's vector counts the sends it had seen; shuffled arrival
    for (let t = 0; t < 200; t++) {
        const n = 3, V = Array.from({ length: n }, () => new Array(n).fill(0)), msgs = [];
        for (let k = 0; k < 12; k++) { const p = Math.floor(r() * n); if (msgs.length && r() < 0.5) { const m = msgs[Math.floor(r() * msgs.length)]; for (let i = 0; i < n; i++) V[p][i] = Math.max(V[p][i], m.vec[i]); } V[p][p]++; msgs.push({ from: p, vec: V[p].slice(), id: k }); }
        const shuffled = msgs.slice().sort(() => r() - 0.5), { order, stuck } = C.causalDeliver(n, shuffled);
        ok(stuck.length === 0 && order.length === msgs.length, 'all delivered');
        order.forEach((m, i) => order.slice(i + 1).forEach(later => ok(C.compareVec(later.vec, m.vec) !== 'before', 'causal order')));
    }
    return 'over ' + pairs.toLocaleString('en-US') + ' pairs of events in 300 random runs, vector clocks said before, after or concurrent exactly as reachability did, and Lamport clocks always increased along happened-before; ' + lamportFalse.toLocaleString('en-US') + ' of ' + conc.toLocaleString('en-US') + ' concurrent pairs had different Lamport times, an order Lamport clocks cannot tell from a causal one; causal delivery released 200 shuffled batches of messages in an order consistent with happened-before';
};
