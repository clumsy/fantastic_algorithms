'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 2000; t++) { const n = 2 + R(8); ok(C.cycles(C.sattolo([...Array(n).keys()])).length === 1, 'one cycle'); }
    const c = {}; for (let t = 0; t < 60000; t++) { const k = C.fisherYates([0, 1, 2]).join(''); c[k] = (c[k] || 0) + 1; }
    ok(Object.keys(c).length === 6 && Object.values(c).every(v => Math.abs(v / 60000 - 1 / 6) < 0.01), 'uniform');
    {
    // the post's draws: four cards, and four friends who give presents
    const lots = list => { let k = 0; return n => () => (list[k++] + 0.5) / n(k); };
    const cards = C.fisherYates([1, 2, 3, 4], lots([1, 2, 0])(k => 5 - k)), gifts = C.sattolo([0, 1, 2, 3], lots([1, 0, 0])(k => 4 - k));
    ok(cards.join('') === '4132' && gifts.join('') === '3201' && C.cycles(gifts).join() === '4', 'cards ' + cards + ', presents ' + gifts);
    }
};
