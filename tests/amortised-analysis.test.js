'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's sixteen items, the counter up to eight, and a million items with doubling and with fixed steps
    const six = C.runArray(new Array(16).fill('push'), 4); ok(six.costs.join(' ') === '1 2 3 1 5 1 1 1 9 1 1 1 1 1 1 1' && six.total === 31, 'sixteen items');
    const bc = new C.BinaryCounter(8), ch = []; for (let k = 0; k < 8; k++) ch.push(bc.increment()); ok(ch.join('') === '12131214' && bc.ones() === 1, 'the counter');
    let twice = 0, step = 0; for (let k = 1; k < 1e6; k *= 2) twice += k; for (let k = 1000; k < 1e6; k += 1000) step += k; ok(twice === 1048575 && step === 499500000, 'a million items');
    // dynamic array: any mix of pushes and pops costs at most 3 per operation, and the potential argument holds:
    // real cost + change in potential <= 3 for every single operation
    let worstAvg = 0, worstOne = 0, worstAmort = -Infinity;
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(3000), ops = []; let size = 0;
        for (let i = 0; i < n; i++) { const op = size && R(3) === 0 ? 'pop' : 'push'; ops.push(op); size += op === 'push' ? 1 : -1; }
        const r = C.runArray(ops, 4);
        ok(r.total <= 3 * n, 'total ' + r.total + ' for ' + n);
        let prev = 0;
        r.costs.forEach((c, i) => { worstAmort = Math.max(worstAmort, c + r.phi[i] - prev); prev = r.phi[i]; });
        worstAvg = Math.max(worstAvg, r.total / n); worstOne = Math.max(worstOne, ...r.costs);
    }
    ok(worstAmort <= 3, 'amortised cost per operation ' + worstAmort);
    // the array really stores what was pushed
    const a = new C.DynArray(); for (let i = 0; i < 1000; i++) a.push(i);
    for (let i = 999; i >= 0; i--) ok(a.pop() === i, 'stack order');
    ok(a.cap <= 2, 'shrinks back');
    // shrinking at half instead of a quarter: alternating across a power of two copies every time
    const n = 4096, bad = C.runArray(C.thrashOps(n), 2), good = C.runArray(C.thrashOps(n), 4);
    ok(bad.total > 200 * n && good.total < 3 * n, 'thrash ' + bad.total + ' ' + good.total);
    // binary counter: total flips for n increments are 2n - popcount(n) exactly
    const c = new C.BinaryCounter(); let maxFlip = 0;
    for (let i = 1; i <= 100000; i++) {
        maxFlip = Math.max(maxFlip, c.increment());
        if (i % 997 === 0 || i === 100000) ok(c.flips === 2 * i - c.ones() && c.value() === i, 'counter ' + i);
    }
    // multipop stack: never more than 2 per operation
    for (let t = 0; t < 200; t++) {
        const s = new C.MultipopStack(), m = 1 + R(2000);
        for (let i = 0; i < m; i++) if (R(4)) s.push(i); else s.multipop(R(20));
        ok(s.cost <= 2 * m, 'multipop');
    }
    return 'any mix of pushes and pops on the doubling array cost at most ' + worstAvg.toFixed(2) + ' per operation over 300 random sequences (one push cost up to ' + worstOne + '), and real cost plus the change in potential never exceeded 3; shrinking at half instead of a quarter cost ' + (bad.total / n).toFixed(0) + ' per operation on the alternating sequence, against ' + (good.total / n).toFixed(2) + '; 100,000 counter increments flipped exactly 2n minus the number of ones bits (one increment flipped ' + maxFlip + '); multipop stacks stayed within 2 per operation';
};
