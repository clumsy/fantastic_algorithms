'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 2000; t++) { const n = 2 + R(8); ok(C.cycles(C.sattolo([...Array(n).keys()])).length === 1, 'one cycle'); }
    const c = {}; for (let t = 0; t < 60000; t++) { const k = C.fisherYates([0, 1, 2]).join(''); c[k] = (c[k] || 0) + 1; }
    ok(Object.keys(c).length === 6 && Object.values(c).every(v => Math.abs(v / 60000 - 1 / 6) < 0.01), 'uniform');
};
