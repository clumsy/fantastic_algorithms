'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the workshop: the best plan, its prices, and a little more of each limit
    const shop = [[1, 1], [1, 3], [1, 0]], earn = [3, 2], best = b => +C.simplex(shop, b, earn).value.toFixed(2);
    ok(C.certifies(shop, [4, 7, 3], earn, [3, 1], [2, 0, 1]) && [[4, 7, 3], [4.1, 7, 3], [5, 7, 3], [4, 7, 4], [4, 8, 3]].map(best).join() === '11,11.2,11.67,12,11', 'the workshop');
    const close = (a, b, e = 1e-6) => Math.abs(a - b) <= e * (1 + Math.abs(a) + Math.abs(b));
    let optimal = 0, weak = 0, inf = 0;
    for (let t = 0; t < 1500; t++) {
        const m = 1 + R(5), n = 1 + R(5);
        const A = Array.from({ length: m }, () => Array.from({ length: n }, () => R(11) - 3));
        const b = Array.from({ length: m }, () => R(13) - 2), c = Array.from({ length: n }, () => R(11) - 3);
        const p = C.simplex(A, b, c), d = C.solveDual(A, b, c);
        if (p.status === 'optimal') {
            ok(d.status === 'optimal' && close(p.value, d.value), 'strong duality ' + p.value + ' ' + d.value);
            ok(C.isPrimalFeasible(A, b, p.x) && C.isDualFeasible(A, c, d.y), 'feasible');
            ok(C.complementarySlackness(A, b, c, p.x, d.y), 'complementary slackness');
            ok(C.certifies(A, b, c, p.x, d.y), 'certificate');
            optimal++;
        } else if (p.status === 'unbounded') { ok(d.status === 'infeasible', 'primal unbounded means dual infeasible'); inf++; }
        else if (p.status === 'infeasible') { ok(d.status !== 'optimal', 'primal infeasible means no dual optimum'); inf++; }
        // weak duality on random feasible points: every feasible x is below every feasible y
        if (p.status === 'optimal') for (let k = 0; k < 5; k++) {
            const x = p.x.map(v => v * Math.random()), y = d.y.map(v => v + R(3));
            if (C.isPrimalFeasible(A, b, x) && C.isDualFeasible(A, c, y)) { ok(C.dot(c, x) <= C.dot(b, y) + 1e-7, 'weak duality'); weak++; }
        }
    }
    ok(optimal > 300 && inf > 100, 'cases ' + optimal + ' ' + inf);
    // zero-sum games: the two players' programs give the same value; matching pennies 0, rock-paper-scissors 0
    ok(Math.abs(C.solveGame([[1, -1], [-1, 1]]).value) < 1e-9 && Math.abs(C.solveGame([[0, -1, 1], [1, 0, -1], [-1, 1, 0]]).value) < 1e-9, 'symmetric games');
    for (let t = 0; t < 300; t++) {
        const m = 2 + R(3), n = 2 + R(3), M = Array.from({ length: m }, () => Array.from({ length: n }, () => R(11) - 5)), g = C.solveGame(M);
        ok(close(g.value, g.valueFromRow, 1e-7), 'minimax: both players get the same value');
        const rowWorst = Math.min(...M[0].map((_, j) => M.reduce((s, r, i) => s + g.p[i] * r[j], 0)));
        const colWorst = Math.max(...M.map(r => r.reduce((s, v, j) => s + g.q[j] * v, 0)));
        ok(close(rowWorst, g.value, 1e-7) && close(colWorst, g.value, 1e-7), 'strategies guarantee the value');
    }
    // assignment: the LP optimum equals the best permutation, and the dual prices cover every weight
    const perms = n => n === 0 ? [[]] : perms(n - 1).flatMap(p => Array.from({ length: n }, (_, k) => [...p.slice(0, k), n - 1, ...p.slice(k)]));
    for (let t = 0; t < 150; t++) {
        const n = 1 + R(4), W = Array.from({ length: n }, () => Array.from({ length: n }, () => R(20))), a = C.assignmentLP(W);
        const best = Math.max(...perms(n).map(p => p.reduce((s, j, i) => s + W[i][j], 0)));
        ok(close(a.value, best) && close(a.dualValue, best), 'assignment LP = best permutation');
        for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ok(a.u[i] + a.v[j] >= W[i][j] - 1e-7, 'prices cover weights');
    }
    return 'primal and dual optima equal, with complementary slackness and a certificate, on ' + optimal + ' random programs; ' + inf + ' unbounded or infeasible ones had no dual optimum; weak duality held for ' + weak + ' feasible pairs; 300 random zero-sum games gave the same value to both players; the assignment LP equalled the best permutation on 150 matrices, with prices u_i + v_j covering every weight';
};
