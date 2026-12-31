'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(23);
    let runs = 0, commits = 0, elections = 0, crashes = 0, splits = 0;
    for (let t = 0; t < 120; t++) {
        const n = [3, 5, 5, 7][t % 4], K = C.raftCluster(n, r, { loss: t % 3 === 0 ? 0.05 : 0 });
        let cmd = 0;
        for (let step = 0; step < 6000; step++) {
            C.tick(K);
            if (r() < 0.01) C.submit(K, 'c' + cmd++);
            if (r() < 0.0015) { const id = Math.floor(r() * n); if (K.nodes[id].alive && K.nodes.filter(x => x.alive).length > 1) { C.crash(K, id); crashes++; } }
            if (r() < 0.003) { const id = Math.floor(r() * n); if (!K.nodes[id].alive) C.restart(K, id); }
            if (r() < 0.001) { const cut = Math.floor(r() * n); C.partition(K, [Array.from({ length: n }, (_, i) => i).filter(i => i <= cut), Array.from({ length: n }, (_, i) => i).filter(i => i > cut)]); splits++; }
            if (r() < 0.002) C.heal(K);
            ok(K.violations.length === 0, 'safety ' + K.violations[0]);
        }
        ok(C.checkLogMatching(K) === null, C.checkLogMatching(K));
        // liveness once things calm down: heal, restart everyone, submit, and wait
        C.heal(K); K.nodes.forEach(x => { if (!x.alive) C.restart(K, x.id); });
        K.o.loss = 0;
        let waited = 0; while (!C.leaderOf(K) && waited < 5000) { C.tick(K); waited++; }
        ok(C.leaderOf(K), 'a leader is elected');
        for (let k = 0; k < 5; k++) C.submit(K, 'final' + k);
        for (let k = 0; k < 2000; k++) C.tick(K);
        const L = C.leaderOf(K), last = L.log.length - 1;
        ok(K.nodes.every(x => x.commit === last && x.log[last].cmd === L.log[last].cmd), 'everyone commits the final commands');
        ok(K.violations.length === 0 && C.checkLogMatching(K) === null, 'still safe');
        runs++; commits += K.committed.size; elections += K.leaders.size;
    }
    // a minority partition cannot commit: the old leader on the small side keeps appending, but nothing commits there
    const K = C.raftCluster(5, r);
    while (!C.leaderOf(K)) C.tick(K);
    const old = C.leaderOf(K).id, others = [0, 1, 2, 3, 4].filter(i => i !== old), minority = [old, others[0]], majority = others.slice(1);
    for (let k = 0; k < 300; k++) C.tick(K);
    const before = K.nodes[old].commit;
    C.partition(K, [minority, majority]); C.submit(K, 'lost');
    for (let k = 0; k < 2000; k++) C.tick(K);
    ok(K.nodes[old].commit === before, 'minority cannot commit');
    const newL = C.leaderOf(K); ok(newL && majority.includes(newL.id) && newL.term > K.nodes[old].term - 1, 'majority elects');
    C.submit(K, 'kept'); for (let k = 0; k < 500; k++) C.tick(K);
    C.heal(K); for (let k = 0; k < 2000; k++) C.tick(K);
    ok(K.nodes.every(x => !x.log.some(e => e.cmd === 'lost')) && K.nodes.every(x => x.log.some(e => e.cmd === 'kept')), 'the uncommitted entry is overwritten after healing');
    return runs + ' randomized runs of 3, 5 and 7 servers with crashes (' + crashes + '), partitions (' + splits + ') and lost messages kept one leader per term, leader completeness, log matching and identical applied commands at every step, through ' + elections.toLocaleString('en-US') + ' elected terms and ' + commits.toLocaleString('en-US') + ' committed entries; after healing, every run elected a leader and committed new commands on all servers; a leader cut off in a minority could not commit, and its uncommitted entry was overwritten after healing';
    {
    // the post's five notebooks: after the leader and one copy are gone, only somebody with the decision can win
    const five = C.raftCluster(5, r); for (let i = 0; i < 1500; i++) C.tick(five); const first = C.leaderOf(five); ok(first && C.submit(five, 'green door'), 'a leader');
    for (let i = 0; i < 400; i++) C.tick(five); const has = x => x.log.some(e => e.cmd === 'green door'), other = five.nodes.find(x => x !== first && has(x)); C.crash(five, first.id); C.crash(five, other.id);
    for (let i = 0; i < 3000; i++) C.tick(five); const next = C.leaderOf(five); ok(next && has(next) && !five.violations.length, 'the green door survives');
    }
};
