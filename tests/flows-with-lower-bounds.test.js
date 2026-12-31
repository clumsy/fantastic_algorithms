'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force over every integer flow within the bounds
    const brute = (n, E, s, t) => {
        let best = null, worst = null, any = false; const f = new Array(E.length);
        const go = i => {
            if (i === E.length) {
                const bal = new Array(n).fill(0); E.forEach(([u, v], j) => { bal[u] -= f[j]; bal[v] += f[j]; });
                for (let v = 0; v < n; v++) if (v !== s && v !== t && bal[v] !== 0) return;
                if (s < 0) { if (bal.every(b => b === 0)) any = true; return; }
                if (bal[t] !== -bal[s] || bal[t] < 0) return;          // a flow from s to t: value at least 0
                any = true; if (best === null || bal[t] > best) best = bal[t]; if (worst === null || bal[t] < worst) worst = bal[t];
                return;
            }
            for (let x = E[i][2]; x <= E[i][3]; x++) { f[i] = x; go(i + 1); }
        };
        go(0); return { any, best, worst };
    };
    const check = (n, E, flow, s, t) => {
        if (!flow.every((x, i) => x >= E[i][2] && x <= E[i][3])) return false;
        const bal = new Array(n).fill(0); E.forEach(([u, v], j) => { bal[u] -= flow[j]; bal[v] += flow[j]; });
        for (let v = 0; v < n; v++) if (v !== s && v !== t && bal[v] !== 0) return false;
        return true;
    };
    let circ = 0, feas = 0, maxes = 0;
    for (let tr = 0; tr < 1500; tr++) {
        const n = 2 + R(3), m = 1 + R(5), E = Array.from({ length: m }, () => { const u = R(n); let v = R(n - 1); if (v >= u) v++; const lo = R(3); return [u, v, lo, lo + R(3)]; });
        // circulations
        const c = C.feasibleFlow(n, E), b0 = brute(n, E, -1, -1);
        ok((c !== null) === b0.any, 'circulation exists ' + JSON.stringify(E));
        if (c) { ok(check(n, E, c.flow, -1, -1), 'circulation valid'); circ++; }
        // s-t flows
        const s = 0, t = n - 1, mf = C.maxFlowWithLowerBounds(n, E, s, t), b1 = brute(n, E, s, t);
        ok((mf !== null) === b1.any, 'feasible ' + JSON.stringify(E));
        if (mf) {
            ok(check(n, E, mf.flow, s, t), 'flow valid');
            const bal = mf.flow.reduce((a, x, j) => a + (E[j][1] === t ? x : 0) - (E[j][0] === t ? x : 0), 0);
            ok(mf.value === b1.best && bal === b1.best, 'maximum ' + mf.value + ' vs ' + b1.best + ' ' + JSON.stringify(E));
            const mn = C.minFlowWithLowerBounds(n, E, s, t);
            ok(mn && check(n, E, mn.flow, s, t) && mn.value === b1.worst, 'minimum ' + (mn && mn.value) + ' vs ' + b1.worst);
            feas++; maxes++;
        }
    }
    {
    // the post's seven nurses: s, two teams, three shifts, t; with a night shift for four there is no plan
    const day = night => [[0, 1, 4, 4], [0, 2, 3, 3], [1, 3, 0, 4], [1, 4, 0, 4], [2, 4, 0, 3], [2, 5, 0, 3], [3, 6, 2, 3], [4, 6, 2, 4], [5, 6, ...night]];
    const plan = C.maxFlowWithLowerBounds(7, day([2, 3]), 0, 6); ok(plan.value === 7 && plan.flow.slice(6).every((f, i) => f >= 2 && f <= [3, 4, 3][i]) && C.maxFlowWithLowerBounds(7, day([4, 4]), 0, 6) === null, 'nurses ' + JSON.stringify(plan));
    }
    return '1500 random networks with lower bounds: a circulation found exactly when one exists (' + circ + ' times), and the largest and smallest s-t flows matched brute force over every integer flow in ' + maxes + ' feasible cases';
};
