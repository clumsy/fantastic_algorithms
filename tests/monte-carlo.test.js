'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's numbers: the run with two dice, the rule 1 / sqrt(n), the walk, four measurements, a pair for e^x, and birthdays
    const dice = C.makeRng(2), die = () => 1 + Math.floor(dice() * 6), shares = []; let tens = 0, throws = 0;
    for (const n of [10, 100, 1000, 10000, 100000, 1000000]) { for (; throws < n; throws++) if (die() + die() >= 10) tens++; shares.push((100 * tens / n).toFixed(2)); ok(Math.abs(tens / n - 1 / 6) < 1 / Math.sqrt(n), 'within the rule'); }
    ok(shares.join() === '10.00,18.00,18.50,16.48,16.73,16.70', 'two dice ' + shares);
    let within = 0; for (let t = 0; t < 2000; t++) { const r = C.makeRng(90000 + t); let water = 0; for (let i = 0; i < 100; i++) if (r() < 0.3) water++; if (Math.abs(water / 100 - 0.3) <= 0.1) within++; }
    ok(within / 2000 > 0.95, 'a hundred darts, off by at most 10%: ' + within);
    for (let n = 1; n <= 10; n++) { let sum = 0; for (let k = 0; k < 2 ** n; k++) { const at = [...k.toString(2).padStart(n, '0')].reduce((a, b) => a + (b === '1' ? 1 : -1), 0); sum += at * at; } ok(sum / 2 ** n === n, 'the walk of ' + n); }
    let turn = 0; const four = C.estimate(() => [4, 6, 5, 9][turn++], 4, null); ok(four.mean === 6 && four.sd.toFixed(1) === '2.2' && (2 * four.se).toFixed(1) === '2.2', 'four measurements');
    ok(((Math.exp(0.2) + Math.exp(0.8)) / 2).toFixed(2) === '1.72' && (Math.E - 1).toFixed(3) === '1.718', 'a pair');
    const br = C.makeRng(5); let same = 0; for (let i = 0; i < 100000; i++) { const seen = new Set(); while (seen.size < 23) { const d = Math.floor(br() * 365); if (seen.has(d)) { same++; break; } seen.add(d); } }
    ok((same / 1000).toFixed(1) === '50.8', 'birthdays ' + same);
    // the error shrinks like 1 / sqrt(n): 100 times more samples, 10 times smaller standard error
    const e1 = C.estimate(C.piSample, 10000, C.makeRng(1)), e2 = C.estimate(C.piSample, 1000000, C.makeRng(2));
    ok(Math.abs(e1.se / e2.se - 10) < 0.3, 'se ratio ' + e1.se / e2.se);
    ok(Math.abs(e2.mean - Math.PI) < 4 * e2.se, 'pi ' + e2.mean);
    // the exact standard deviation of 4 * indicator is 4 sqrt(p (1 - p)) with p = pi / 4
    const sdPi = 4 * Math.sqrt(Math.PI / 4 * (1 - Math.PI / 4));
    ok(Math.abs(e2.sd - sdPi) < 0.01, 'sd ' + e2.sd + ' ' + sdPi);
    // 95% intervals contain the truth about 95% of the time
    let cover = 0; const T = 2000;
    for (let t = 0; t < T; t++) { const e = C.estimate(C.integralSample(x => x * x), 400, C.makeRng(100 + t)); if (e.lo <= 1 / 3 && 1 / 3 <= e.hi) cover++; }
    ok(Math.abs(cover / T - 0.95) < 0.015, 'coverage ' + cover / T);
    // variance reduction on the integral of e^x over [0, 1] = e - 1
    const f = Math.exp, truth = Math.E - 1, n = 20000;
    const plain = C.estimate(C.integralSample(f), n, C.makeRng(7)), anti = C.estimate(C.antitheticSample(f), n / 2, C.makeRng(7));
    const cv = C.controlVariate(f, u => 1 + u, 1.5, n, C.makeRng(7));
    ok(Math.abs(plain.mean - truth) < 4 * plain.se && Math.abs(anti.mean - truth) < 4 * anti.se && Math.abs(cv.mean - truth) < 4 * cv.se, 'unbiased');
    const gainA = plain.sd ** 2 / (anti.sd ** 2 * 2), gainC = plain.sd ** 2 / cv.sd ** 2;   // per function evaluation
    ok(gainA > 10 && gainC > 30, 'variance reduction ' + gainA + ' ' + gainC);
    // importance sampling for a rare event, P(Z > 4) = 3.17e-5
    const p4 = C.normalTail(4), imp = C.estimate(C.tailImportance(4), 10000, C.makeRng(9)), raw = C.estimate(C.tailPlain(4), 10000, C.makeRng(9));
    ok(Math.abs(p4 - 3.1671e-5) < 2e-8, 'tail ' + p4);
    ok(Math.abs(imp.mean / p4 - 1) < 0.05 && Math.abs(imp.mean - p4) < 4 * imp.se, 'importance ' + imp.mean);
    // the Cauchy mean never settles: its spread does not shrink with n
    const spread = m => { const v = []; for (let t = 0; t < 400; t++) v.push(C.estimate(C.cauchySample, m, C.makeRng(5000 + t * 7 + m)).mean); v.sort((a, b) => a - b); return v[300] - v[100]; };
    const s10 = spread(10), s1000 = spread(1000);
    ok(s1000 > 0.6 * s10 && s10 > 1, 'cauchy ' + s10 + ' ' + s1000);
    return 'the standard error fell ' + (e1.se / e2.se).toFixed(2) + ' times from 10,000 to 1,000,000 samples; pi estimated as ' + e2.mean.toFixed(4) + ' +- ' + (1.96 * e2.se).toFixed(4) + '; 95% intervals covered the truth in ' + (100 * cover / T).toFixed(1) + '% of 2,000 runs; for the integral of e^x, antithetic pairs cut the variance per evaluation ' + gainA.toFixed(0) + ' times and a control variate ' + gainC.toFixed(0) + ' times; importance sampling estimated P(Z > 4) = 3.17e-5 within ' + (100 * Math.abs(imp.mean / p4 - 1)).toFixed(1) + '% from 10,000 samples, where plain sampling saw ' + Math.round(raw.mean * 10000) + ' hits; the middle half of Cauchy means had width ' + s10.toFixed(2) + ' at n = 10 and ' + s1000.toFixed(2) + ' at n = 1,000';
};
