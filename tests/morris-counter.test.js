'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let sum = 0, R2 = 4000;
    for (let r = 0; r < R2; r++) { const m = new C.MorrisCounter(0.1); for (let i = 0; i < 1000; i++) m.increment(); sum += m.estimate(); }
    ok(Math.abs(sum / R2 / 1000 - 1) < 0.02, 'unbiased: mean ' + sum / R2);
};
