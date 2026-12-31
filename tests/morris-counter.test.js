'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let sum = 0, R2 = 4000;
    for (let r = 0; r < R2; r++) { const m = new C.MorrisCounter(0.1); for (let i = 0; i < 1000; i++) m.increment(); sum += m.estimate(); }
    ok(Math.abs(sum / R2 / 1000 - 1) < 0.02, 'unbiased: mean ' + sum / R2);
    {
    // the post's eight cars, with the coins it names, and one car at step 3
    const heads = [0, 1, 0, 1, 1, 0, 1, 1]; let car = 0; const k = new C.MorrisCounter(1, () => [0, 0.9, 0.1, 0.9, 0.9, 0.1, 0.9, 0.9][car]), shows = [];
    for (; car < 8; car++) { k.increment(); shows.push(k.c); }
    ok(shows.join('') === '11222333', 'eight cars: ' + shows.join(''));
    ok(k.estimate() === 7, 'three means seven');
    }
};
