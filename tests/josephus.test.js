'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const sim = (n, k) => { const a = [...Array(n).keys()], out = []; let i = 0; while (a.length) { i = (i + k - 1) % a.length; out.push(a.splice(i, 1)[0]); } return out; };
    for (let n = 1; n <= 200; n++) for (const k of [1, 2, 3, 4, 7, 13, 100, 250]) {
        const order = sim(n, k), last = order[n - 1];
        ok(C.josephus(n, k) === last, 'J(' + n + ', ' + k + ')');
        ok(C.josephusFast(n, k) === last, 'fast J(' + n + ', ' + k + ')');
        if (k === 2) ok(C.josephusTwo(n) === last, 'J(' + n + ', 2)');
        if (n <= 120) ok(JSON.stringify(C.eliminationOrder(n, k)) === JSON.stringify(order), 'order');
    }
    // huge n, small k
    ok(C.josephusFast(1e9, 2) === C.josephusTwo(1e9), 'billion, k = 2');
    for (let t = 0; t < 30; t++) { const n = 1 + R(200000), k = 2 + R(5); ok(C.josephusFast(n, k) === C.josephus(n, k), 'random big ' + n + ' ' + k); }
    return 'the recurrence, the closed form for k = 2, the O(k log n) version and the elimination order all match simulation; J(10^9, 2) = ' + C.josephusTwo(1e9) + ' (counting from 0)';
};
