'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const counts = new Array(8).fill(0), T = 40000, idx = [...Array(8).keys()];
    for (let t = 0; t < T; t++) C.reservoir(idx, 3, C.randInt).forEach(i => counts[i]++);
    counts.forEach(c => ok(Math.abs(c / T - 3 / 8) < 0.015, 'frequency ' + c / T));
    ok(C.reservoir([1, 2], 5, C.randInt).length === 2, 'short stream');
};
