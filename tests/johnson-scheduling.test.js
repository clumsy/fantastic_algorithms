'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = n => { const out = [], a = [...Array(n).keys()]; const go = k => { if (k === n) { out.push(a.slice()); return; } for (let i = k; i < n; i++) { [a[k], a[i]] = [a[i], a[k]]; go(k + 1); [a[k], a[i]] = [a[i], a[k]]; } }; go(0); return out; };
    let worstRatio = 0;
    for (let t = 0; t < 600; t++) {
        const n = 1 + R(7), jobs = Array.from({ length: n }, () => [1 + R(20), 1 + R(20)]);
        const best = Math.min(...perms(n).map(o => C.makespan(jobs, o))), J = C.makespan(jobs, C.johnson(jobs));
        ok(J === best, 'Johnson ' + J + ' vs best ' + best + ' ' + JSON.stringify(jobs));
        const given = C.makespan(jobs, [...Array(n).keys()]); worstRatio = Math.max(worstRatio, given / best);
        const S = C.schedule(jobs, C.johnson(jobs));
        ok(S.every((s, k) => s.b[0] >= s.a[1] && (!k || (s.a[0] === S[k - 1].a[1] && s.b[0] >= S[k - 1].b[1]))), 'schedule is consistent');
    }
    // the makespan is at least the total on either machine plus the smallest piece the other must wait or idle for
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(50), jobs = Array.from({ length: n }, () => [1 + R(100), 1 + R(100)]), M = C.makespan(jobs, C.johnson(jobs));
        const sa = jobs.reduce((s, j) => s + j[0], 0), sb = jobs.reduce((s, j) => s + j[1], 0);
        ok(M >= sa + Math.min(...jobs.map(j => j[1])) && M >= sb + Math.min(...jobs.map(j => j[0])), 'lower bounds');
    }
    {
    // the post's five loads, and the two it begins with
    const loads = [[60, 20], [30, 60], [40, 50], [50, 10], [50, 40]], best = C.johnson(loads);
    ok(best.join() === '1,2,4,0,3' && C.makespan(loads, best) === 240 && C.makespan(loads, [0, 1, 2, 3, 4]) === 270 && C.makespan(loads, [0, 1]) === 150 && C.makespan(loads, [1, 0]) === 110, 'laundry');
    }
    return 'Johnson\'s order is optimal on 600 random sets of up to 7 jobs, checked against all orders; the given order was up to ' + ((worstRatio - 1) * 100).toFixed(0) + '% longer';
};
