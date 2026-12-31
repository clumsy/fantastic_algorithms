'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // formulas that satisfy the Local Lemma condition: always solved, with average resamplings below m / d
    let solved = 0, ratio = 0, runs = 0;
    for (const [n, m, k] of [[400, 300, 8], [2000, 1000, 7], [4000, 1000, 6]]) {
        for (let t = 0; t < 6; t++) {
            const F = C.randomFormula(n, m, k), d = C.dependencyDegree(n, F);
            if (!C.lllHolds(k, d)) continue;
            let total = 0; const R = 20;
            for (let r = 0; r < R; r++) {
                const res = C.moserTardos(n, F);
                ok(res && F.every(c => !C.falseClause(c, res.x)), 'satisfies every clause');
                total += res.steps;
            }
            ok(total / R <= m / Math.max(1, d), 'resamplings ' + total / R + ' above m/d = ' + m / d);
            ratio = Math.max(ratio, total / R / (m / Math.max(1, d)));
            solved++; runs += R;
        }
    }
    ok(solved >= 10, 'enough instances met the condition: ' + solved);
    // the trivial bound: a formula with all 2^k sign patterns on the same k variables is unsatisfiable, and the
    // condition fails for it (d = 2^k - 1)
    const k = 3, U = []; for (let s = 0; s < 8; s++) U.push([1, 2, 3].map((v, i) => s >> i & 1 ? v : -v));
    ok(!C.lllHolds(k, C.dependencyDegree(3, U)) && C.moserTardos(3, U, 2000) === null, 'unsatisfiable');
    return solved + ' random 6-, 7- and 8-CNF formulas meeting the Local Lemma condition, ' + runs + ' runs: every run satisfied all clauses, with average resamplings at most ' + (100 * ratio).toFixed(0) + '% of the m/d bound; the unsatisfiable 3-variable formula is not solved';
    {
    // the post's six guests: who complains after each of the tosses it shows
    const wish = [[1, 2, -3], [3, -4, 5], [-5, 6, -1]], says = s => wish.map((w, i) => C.falseClause(w, [0, ...s].map(v => v === '1')) ? i : '').join('');
    ok(['221122', '122122', '122112', '122111'].map(says).join() === '0,1,2,', 'a wedding ' + ['221122', '122122', '122112', '122111'].map(says));
    }
};
