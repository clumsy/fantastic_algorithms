'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let yes = 0;
    for (let t = 0; t < 600; t++) {
        const n = R(9), xs = Array.from({ length: n }, () => R(12));
        let exists = false;
        const total = xs.reduce((s, x) => s + x, 0);
        if (total % 3 === 0) for (let m = 0; m < 3 ** n && !exists; m++) { const s = [0, 0, 0]; let q = m; for (let i = 0; i < n; i++) { s[q % 3] += xs[i]; q = Math.floor(q / 3); } if (s[0] === s[1] && s[1] === s[2]) exists = true; }
        const g = C.threePartition(xs);
        ok((g !== null) === exists, 'exists ' + xs);
        if (g) { yes++; const s = [0, 0, 0]; g.forEach((k, i) => s[k - 1] += xs[i]); ok(s[0] === s[1] && s[1] === s[2] && g.every(k => k >= 1 && k <= 3), 'groups have equal sums'); }
    }
    return yes + ' of 600 random multisets can be split three ways, all agreeing with trying every assignment';
};
