'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
      const U = 1 + R(30), S = new C.SparseSet(U, () => R(2 * U) - 3), ref = new Set();
      for (let op = 0; op < 200; op++) { const x = R(U), r = Math.random();
        if (r < 0.45) { ok(S.add(x) === !ref.has(x), 'add'); ref.add(x); } else if (r < 0.9) { ok(S.delete(x) === ref.has(x), 'delete'); ref.delete(x); } else { S.clear(); ref.clear(); }
        for (let y = 0; y < U; y++) ok(S.has(y) === ref.has(y), 'has'); }
    }
    {
    // the post's school: yesterday's seven, evening, then 7, 2 and 5 come (counted from 1 in the text, from 0 here)
    const day = new C.SparseSet(10); [6, 4, 10, 1, 8, 9, 3].forEach(x => day.add(x - 1)); day.clear(); [7, 2, 5].forEach(x => day.add(x - 1));
    ok(day.sparse[3] === 1 && day.dense[1] === 1 && !day.has(3) && day.sparse[8] === 5 && !day.has(8) && day.has(4), 'child 4 has an old note, 9 too, and 5 is here');
    day.delete(6); ok(day.dense[0] === 4 && day.sparse[4] === 0 && day.n === 2 && !day.has(6), 'child 7 goes home and 5 moves up');
    }
};
