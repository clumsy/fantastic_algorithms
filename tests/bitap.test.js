'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const sellers = (t, p, k) => { let col = Array.from({ length: p.length + 1 }, (_, i) => i), out = [];
      for (let i = 0; i < t.length; i++) { const nc = [0]; for (let j = 1; j <= p.length; j++) nc[j] = Math.min(col[j-1] + (p[j-1] === t[i] ? 0 : 1), col[j] + 1, nc[j-1] + 1); col = nc; if (col[p.length] <= k) out.push(i); } return out; };
    for (let t = 0; t < 1500; t++) { const tx = Array.from({ length: R(30) }, () => 'abc'[R(3)]).join(''), p = Array.from({ length: 1 + R(6) }, () => 'abc'[R(3)]).join(''), k = R(3);
      ok(JSON.stringify(C.approxShiftAnd(tx, p, k)) === JSON.stringify(sellers(tx, p, k)), 'approx');
      ok(JSON.stringify(C.shiftAnd(tx, p)) === JSON.stringify(sellers(tx, p, 0)), 'exact'); }
    {
    // the post's banana and brown
    const floor = []; ok(C.shiftAnd('banana', 'ana', floor).join() === '3,5' && floor.join() === '0,1,2,5,2,5', 'banana ' + floor);
    ok(C.approxShiftAnd('brown', 'brwn', 1).join() === '4' && C.shiftAnd('brown', 'brwn').length === 0, 'brown');
    }
};
