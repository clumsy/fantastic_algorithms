'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's nine rooms: 3 before the circle, 6 in it, 30 and 25 signs; the number that is there twice; the hidden circle modulo 97
    const room = x => (x * x + 7) % 22, w = [0]; while (w.length < 13) w.push(room(w[w.length - 1]));
    ok(w.join() === '0,7,12,19,16,21,8,5,10,19,16,21,8', 'rooms ' + w);
    const a = C.floyd(room, 0), b = C.brent(room, 0); ok(a.mu === 3 && a.lambda === 6 && a.evals === 30 && b.mu === 3 && b.lambda === 6 && b.evals === 25, 'signs read ' + a.evals + ' ' + b.evals);
    const twice = [1, 3, 4, 2, 2], d = C.floyd(x => twice[x], 0); let e = 0; for (let k = 0; k < d.mu; k++) e = twice[e]; ok(e === 2, 'twice');
    const h = [2]; while (h.length < 7) h.push((h[h.length - 1] ** 2 + 1) % 8051); ok(h.join() === '2,5,26,677,7474,2839,871' && h.map(x => x % 97).join() === '2,5,26,95,5,26,95' && 8051 === 83 * 97, 'hidden circle ' + h);
    for (let t = 0; t < 1500; t++) { const m = 2 + R(300), c = R(m), f = x => (x * x + c) % m, x0 = R(m);
      const seen = new Map(); let x = x0, i = 0; while (!seen.has(x)) { seen.set(x, i++); x = f(x); } const mu = seen.get(x), lam = i - mu;
      for (const r of [C.floyd(f, x0), C.brent(f, x0)]) ok(r.mu === mu && r.lambda === lam, 'mu/lambda'); }
};
