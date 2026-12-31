'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) { const nc = 1 + R(6), rows = Array.from({ length: 1 + R(9) }, () => [...new Set(Array.from({ length: 1 + R(3) }, () => R(nc)))].sort());
      let count = 0; for (let m = 0; m < 1 << rows.length; m++) { const cov = new Array(nc).fill(0); rows.forEach((r, i) => { if (m >> i & 1) r.forEach(c => cov[c]++); }); if (cov.every(x => x === 1)) count++; }
      ok(C.dlx(nc, rows).length === count, 'solution count'); }
    const g = '530070000600195000098000060800060003400803001700020006060000280000419005000080079'.split('').map(Number);
    const { rows, meta } = C.sudokuRows(g); ok(C.dlx(324, rows, 2).length === 1, 'sudoku unique');
    {
    // the post's plan for the week: Ann, Bob, Cleo, Dan, Eva and Finn
    const week = C.dlx(7, [[2, 4, 5], [0, 3, 6], [1, 2, 5], [0, 3], [1, 6], [3, 4, 6]]); ok(week.length === 1 && [...week[0]].sort().join() === '0,3,4', 'the plan ' + week);
    const st = { nodes: 0 }; C.dlx(324, rows, 2, st); ok(st.nodes === 82, 'steps for the Sudoku ' + st.nodes);
    }
};
