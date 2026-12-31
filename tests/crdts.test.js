'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(17), pick = a => a[Math.floor(r() * a.length)];
    const eqJSON = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    // the merge laws on random counter states
    const randG = () => { let s = C.gCounter.empty(); for (let k = 0; k < 5; k++) s = C.gCounter.inc(s, pick('abc'), 1 + Math.floor(r() * 5)); return s; };
    for (let t = 0; t < 300; t++) {
        const a = randG(), b = randG(), c = randG(), m = C.gCounter.merge, v = C.gCounter.value;
        ok(v(m(a, b)) === v(m(b, a)) && v(m(m(a, b), c)) === v(m(a, m(b, c))) && v(m(a, a)) === v(a), 'semilattice');
    }
    // replicas that do random updates and gossip their state in random pairs converge to the same value, and the counter is exact
    let rounds = 0;
    for (let t = 0; t < 100; t++) {
        const R = ['a', 'b', 'c', 'd'], S = Object.fromEntries(R.map(x => [x, C.pnCounter.empty()])), O = Object.fromEntries(R.map(x => [x, C.orSet.empty()]));
        let total = 0, tag = 0; const truth = new Map();
        for (let k = 0; k < 60; k++) {
            const x = pick(R), y = pick(R), op = r();
            if (op < 0.3) { const d = Math.floor(r() * 11) - 5; S[x] = C.pnCounter.inc(S[x], x, d); total += d; }
            else if (op < 0.5) { const e = pick('pqrs'); O[x] = C.orSet.add(O[x], x, e, x + (tag++)); }
            else if (op < 0.6) { const e = pick('pqrs'); O[x] = C.orSet.remove(O[x], e); }
            else { S[y] = C.pnCounter.merge(S[y], S[x]); O[y] = C.orSet.merge(O[y], O[x]); }
        }
        // anti-entropy: everyone merges everyone, in a random order, twice
        for (let k = 0; k < 2; k++) for (const x of R.slice().sort(() => r() - 0.5)) for (const y of R) { S[y] = C.pnCounter.merge(S[y], S[x]); O[y] = C.orSet.merge(O[y], O[x]); }
        ok(R.every(x => C.pnCounter.value(S[x]) === total), 'counter exact');
        ok(R.every(x => eqJSON(C.orSet.value(O[x]), C.orSet.value(O.a))), 'set converges');
        rounds++;
    }
    // add wins: a remove that has not seen a concurrent add does not undo it
    let A = C.orSet.add(C.orSet.empty(), 'a', 'x', 't1'), B = C.orSet.merge(C.orSet.empty(), A);
    B = C.orSet.remove(B, 'x'); A = C.orSet.add(A, 'a', 'x', 't2');
    ok(eqJSON(C.orSet.value(C.orSet.merge(A, B)), ['x']) && eqJSON(C.orSet.value(B), []), 'add wins');
    // last writer wins
    const L = C.lwwRegister, w1 = L.set(L.empty(), 'a', 5, 'red'), w2 = L.set(L.empty(), 'b', 7, 'blue');
    ok(L.value(L.merge(w1, w2)) === 'blue' && L.value(L.merge(w2, w1)) === 'blue', 'lww');
    // collaborative text: three replicas edit concurrently; operations reach the others in different causal orders
    let edits = 0;
    for (let t = 0; t < 150; t++) {
        const R = ['a', 'b', 'c'], doc = Object.fromEntries(R.map(x => [x, C.rgaNew()])), log = [], seen = Object.fromEntries(R.map(x => [x, new Set()]));
        const deliver = (x, i) => { if (!seen[x].has(i)) { for (const d of log[i].deps) deliver(x, d); seen[x].add(i); C.rgaApply(doc[x], log[i].op); } };
        for (let k = 0; k < 30; k++) {
            const x = pick(R), d = doc[x], len = C.rgaText(d).length;
            let op;
            if (len && r() < 0.25) op = C.rgaDeleteOp(d, Math.floor(r() * len)); else op = C.rgaInsertOp(d, x, Math.floor(r() * (len + 1)), pick('abcdefgh'));
            log.push({ op, deps: [...seen[x]] }); seen[x].add(log.length - 1); C.rgaApply(d, op); edits++;
            if (r() < 0.3) { const y = pick(R), i = Math.floor(r() * log.length); deliver(y, i); }
        }
        for (const x of R) for (const i of log.map((_, i) => i).sort(() => r() - 0.5)) deliver(x, i);
        ok(R.every(x => C.rgaText(doc[x]) === C.rgaText(doc.a)), 'text converges ' + R.map(x => C.rgaText(doc[x])));
    }
    // two users typing at the same place get their words side by side, not interleaved
    const a = C.rgaNew(), b = C.rgaNew(), opsA = [], opsB = [];
    for (const ch of 'cat') { const o = C.rgaInsertOp(a, 'a', C.rgaText(a).length, ch); C.rgaApply(a, o); opsA.push(o); }
    for (const ch of 'dog') { const o = C.rgaInsertOp(b, 'b', C.rgaText(b).length, ch); C.rgaApply(b, o); opsB.push(o); }
    opsB.forEach(o => C.rgaApply(a, o)); opsA.forEach(o => C.rgaApply(b, o));
    ok(C.rgaText(a) === C.rgaText(b) && ['catdog', 'dogcat'].includes(C.rgaText(a)), 'no interleaving ' + C.rgaText(a));
    {
        // the post's two doors: 2 at A, then 3 more at A and 4 at B, and the larger number for each door; calling twice changes nothing
        const first = C.gCounter.inc(C.gCounter.empty(), 'A', 2), ann = C.gCounter.inc(first, 'A', 3), bob = C.gCounter.inc(first, 'B', 4), both = C.gCounter.merge(ann, bob);
        ok(C.gCounter.value(ann) === 5 && C.gCounter.value(bob) === 6 && C.gCounter.value(both) === 9 && eqJSON(C.gCounter.merge(both, bob), both), 'two doors');
    }
    return 'grow-only counters merged commutatively, associatively and idempotently; in ' + rounds + ' random runs of 4 gossiping replicas, counters ended exactly at the sum of all updates and observed-remove sets agreed, with adds winning over concurrent removes; ' + edits.toLocaleString('en-US') + ' concurrent text edits on 3 replicas, delivered in different causal orders, converged to the same text every time, and two words typed at the same place came out as ' + C.rgaText(a) + ', not interleaved';
};
