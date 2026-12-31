'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's six numbers, its birthdays, and how long random numbers last
    const run = C.divisibleRun([4, 9, 1, 7, 5, 3]); ok(JSON.stringify(run).includes('3') && JSON.stringify(run).includes('5'), 'six numbers ' + JSON.stringify(run));
    ok([10, 23, 40, 57].map(k => Math.round(100 * C.collisionProbability(k, 365))).join() === '12,51,89,99' && 23 * 22 / 2 === 253 && 57 * 56 / 2 === 1596, 'birthdays');
    ok(Math.round(Math.sqrt(2 * Math.log(2) * 2 ** 32) / 1000) === 77 && Math.round(Math.sqrt(2 * Math.log(2) * 2 ** 64) / 1e9) === 5 && String(2n ** 128n).length === 39, 'random numbers');
    // a run with sum divisible by n always exists and is found
    for (let t = 0; t < 2000; t++) {
        const n = 1 + R(60), a = Array.from({ length: n }, () => R(2001) - 1000), r = C.divisibleRun(a);
        ok(r && r[0] < r[1] && r[1] <= n, 'found');
        const s = a.slice(r[0], r[1]).reduce((x, y) => x + y, 0);
        ok(((s % n) + n) % n === 0, 'divisible');
    }
    // the rho: any function on n values repeats within n + 1 steps; tail + cycle = steps
    let maxSteps = 0;
    for (let t = 0; t < 500; t++) {
        const n = 1 + R(500), tab = Array.from({ length: n }, () => R(n)), r = C.rhoShape(x => tab[x], R(n));
        ok(r.steps <= n && r.tail + r.cycle === r.steps && r.cycle >= 1, 'rho');
        maxSteps = Math.max(maxSteps, r.steps / n);
    }
    // birthday: 23 people for 365 days; the expected first repeat is close to sqrt(pi n / 2)
    ok(C.birthdayThreshold(365) === 23 && Math.abs(C.collisionProbability(23, 365) - 0.5073) < 1e-4, '23');
    ok(Math.abs(C.expectedFirstCollision(365) - 24.6166) < 1e-3, 'expected 24.62 ' + C.expectedFirstCollision(365));
    for (const n of [1e3, 1e5, 1e7]) ok(Math.abs(C.expectedFirstCollision(n) / Math.sqrt(Math.PI * n / 2) - 1) < 0.03, 'sqrt(pi n/2) ' + n);
    // collisions of a 32-bit hash: found, genuine, and after about 82,000 draws on average
    const runs = [];
    for (let seed = 0; seed < 40; seed++) {
        const c = C.findCollision(32, seed);
        ok(c.a !== c.b && C.hash32(c.a, seed) === C.hash32(c.b, seed), 'genuine collision');
        runs.push(c.draws);
    }
    const mean = runs.reduce((x, y) => x + y, 0) / runs.length, want = Math.sqrt(Math.PI * 2 ** 32 / 2);
    ok(Math.abs(mean / want - 1) < 0.25, 'mean draws ' + mean + ' vs ' + want);
    for (const bits of [8, 12, 16, 20]) { let s = 0; for (let seed = 0; seed < 200; seed++) s += C.findCollision(bits, seed).draws; ok(Math.abs(s / 200 / Math.sqrt(Math.PI * 2 ** bits / 2) - 1) < 0.15, 'bits ' + bits); }
    return 'a run with sum divisible by n found in 2,000 random arrays; iterating 500 random functions repeated within n steps (at most ' + maxSteps.toFixed(2) + ' n); 23 people share a birthday with probability 0.5073 and the first repeat is expected at person 24.62; 40 collisions of a 32-bit hash took ' + Math.round(mean).toLocaleString('en-US') + ' draws on average, against sqrt(pi 2^32 / 2) = ' + Math.round(want).toLocaleString('en-US');
};
