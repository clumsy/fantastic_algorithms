'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(41);
    const randGraph = (n, m) => { const E = []; for (let k = 0; k < m; k++) { const a = Math.floor(r() * n), b = Math.floor(r() * n); if (a !== b) E.push([a, b]); } return E; };
    // power iteration against the linear system, with dangling pages and parallel links
    let worst = 0;
    for (let t = 0; t < 200; t++) {
        const n = 2 + Math.floor(r() * 30), E = randGraph(n, Math.floor(r() * 3 * n)), p = C.pagerank(n, E).rank, x = C.pagerankExact(n, E);
        ok(Math.abs(p.reduce((a, b) => a + b, 0) - 1) < 1e-9, 'ranks sum to 1');
        worst = Math.max(worst, ...p.map((v, i) => Math.abs(v - x[i])));
    }
    ok(worst < 1e-9, 'power iteration matches the linear system ' + worst);
    // convergence: the change shrinks by about d per step
    const big = C.pagerank(2000, randGraph(2000, 10000)), h = big.history, fast = Math.pow(h[20] / h[10], 1 / 10);
    // two communities with a single link each way mix slowly, and then the rate is d itself
    const two = []; for (let i = 0; i < 400; i++) for (let k = 0; k < 4; k++) { const off = i < 200 ? 0 : 200; two.push([i, off + Math.floor(r() * 200)]); }
    two.push([0, 300]); two.push([300, 0]);
    const tw = C.pagerank(400, two, { teleport: Array.from({ length: 400 }, (_, i) => i < 200 ? 1 / 300 : 1 / 600) }), ht = tw.history, slow = Math.pow(ht[60] / ht[40], 1 / 20);
    ok(fast < 0.85 && Math.abs(slow - 0.85) < 0.02, 'rates ' + [fast, slow]);
    // the random surfer itself
    const n = 12, E = randGraph(n, 30), sim = C.simulateSurfer(n, E, 400000, 0.85, r), ex = C.pagerankExact(n, E);
    ok(sim.every((v, i) => Math.abs(v - ex[i]) < 0.01), 'simulation');
    // a link from a highly ranked page is worth more than one from an obscure page
    const star = []; for (let i = 1; i < 10; i++) star.push([i, 0]); star.push([0, 10]); star.push([11, 12]);
    const rs = C.pagerank(13, star).rank; ok(rs[10] > 3 * rs[12], 'endorsement weight ' + rs[10] / rs[12]);
    // personalised: ranks fall with distance from the source on a path
    const path = []; for (let i = 0; i < 9; i++) { path.push([i, i + 1]); path.push([i + 1, i]); }
    const pp = C.personalised(10, path, 0); ok(pp[1] > pp[4] && pp[4] > pp[8] && pp[0] > pp[5], 'personalised falls with distance ' + pp.map(v => v.toFixed(3)));
    {
    // the post's three pages: the first clicks and the end, without boredom
    let sh = [1 / 3, 1 / 3, 1 / 3]; const log = [0, 1, 2, 3].map(() => { const s = sh.map(v => v.toFixed(2)).join('/'); sh = [sh[2], sh[0] / 2, sh[0] / 2 + sh[1]]; return s; });
    ok(log.join() === '0.33/0.33/0.33,0.33/0.17/0.50,0.50/0.17/0.33,0.33/0.25/0.42', 'three pages ' + log);
    const last = C.pagerank(3, [[0, 1], [0, 2], [1, 2], [2, 0]], { d: 0.999999 }).rank; ok(last.every((v, i) => Math.abs(v - [0.4, 0.2, 0.4][i]) < 1e-4), 'the end ' + last);
    }
    return 'power iteration matched the exact solution of the linear system to ' + worst.toExponential(1) + ' on 200 random graphs with dangling pages; on 2,000 random pages the change shrank by ' + fast.toFixed(2) + ' per step and needed ' + big.iterations + ' steps for 1e-12, and on two weakly linked communities by ' + slow.toFixed(3) + ', the worst case d = 0.85; a simulated surfer\'s 400,000 steps matched the ranks within 0.01; a page linked from a hub ranked ' + (rs[10] / rs[12]).toFixed(1) + ' times a page linked from a nobody; personalised ranks from one end of a path fell with distance';
};
