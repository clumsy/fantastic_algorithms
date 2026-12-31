'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // exact distribution: feed every string of L bits; runs that need more bits are "undecided". Each outcome's
    // true probability is then within the undecided mass of its count / 2^L.
    const exact = (f, L) => {
        const out = new Map(); let undecided = 0;
        for (let x = 0; x < 2 ** L; x++) {
            let i = 0;
            const bit = () => { if (i >= L) throw 'more'; return (x >> (L - 1 - i++)) & 1; };
            try { const v = f(bit); out.set(v, (out.get(v) || 0) + 1); } catch (e) { if (e !== 'more') throw e; undecided++; }
        }
        return { p: k => (out.get(k) || 0) / 2 ** L, slack: undecided / 2 ** L, keys: [...out.keys()] };
    };
    const L = 16;
    for (let n = 1; n <= 40; n++) {
        const e = exact(bit => C.fastDiceRoller(n, bit), L);
        for (let k = 0; k < n; k++) ok(Math.abs(e.p(k) - 1 / n) <= e.slack + 1e-12, 'FDR ' + n);
        ok(e.keys.every(k => k >= 0 && k < n) && e.slack < 0.01, 'FDR range ' + n);
    }
    let dists = 0;
    for (let t = 0; t < 120; t++) {
        const w = Array.from({ length: 1 + R(6) }, () => R(12));
        if (w.every(x => x === 0)) w[0] = 1;
        const S = w.reduce((a, b) => a + b, 0), e = exact(bit => C.knuthYao(w, bit), L);
        w.forEach((x, i) => ok(Math.abs(e.p(i) - x / S) <= e.slack + 1e-12, 'Knuth-Yao ' + w));
        ok(e.slack < 0.01, 'Knuth-Yao terminates ' + w + ' ' + e.slack);
        dists++;
    }
    for (const p of [0, 0.25, 1 / 3, 0.7, 0.999, 1]) { const e = exact(bit => C.bernoulli(p, bit), L); ok(Math.abs(e.p(1) - p) <= e.slack + 1e-9, 'Bernoulli ' + p); }
    // expected bits: Knuth-Yao below H + 2; dice roller below log2 n + 2; von Neumann unbiased and 1/(p(1-p)) flips per bit
    for (const w of [[1, 1, 1], [1, 2, 3, 4], [1, 99], [5, 5, 5, 5, 5, 5, 5]]) {
        const S = w.reduce((a, b) => a + b, 0), H = -w.reduce((h, x) => h + (x ? x / S * Math.log2(x / S) : 0), 0);
        let used = 0; const T = 40000; const bit = () => { used++; return Math.random() < 0.5 ? 1 : 0; };
        for (let k = 0; k < T; k++) C.knuthYao(w, bit);
        ok(used / T >= H - 0.02 && used / T < H + 2, 'bits ' + w + ': ' + used / T + ' vs H ' + H);
    }
    for (const n of [3, 6, 10, 1000]) { let used = 0; const bit = () => { used++; return Math.random() < 0.5 ? 1 : 0; }; for (let k = 0; k < 20000; k++) C.fastDiceRoller(n, bit); ok(used / 20000 < Math.log2(n) + 2, 'FDR bits ' + n); }
    for (const q of [0.1, 0.5, 0.8]) {
        let flips = 0, ones = 0; const T = 40000, coin = () => { flips++; return Math.random() < q ? 1 : 0; };
        for (let k = 0; k < T; k++) ones += C.vonNeumann(coin);
        const want = 1 / (q * (1 - q));
        ok(Math.abs(ones / T - 0.5) < 0.012 && Math.abs(flips / T / want - 1) < 0.05, 'von Neumann ' + q);
    }
    {
    // the post's averages: 3.6 tosses for one of five, 8/3 for one of three, 2.25 for the four prizes; and % 3 on eight values
    const mean = (f, T = 60000) => { let used = 0; const bit = () => { used++; return R(2); }; for (let i = 0; i < T; i++) f(bit); return used / T; };
    ok(Math.abs(mean(b => C.fastDiceRoller(5, b)) - 3.6) < 0.05 && Math.abs(mean(b => C.fastDiceRoller(3, b)) - 8 / 3) < 0.05 && Math.abs(mean(b => C.knuthYao([3, 2, 2, 1], b)) - 2.25) < 0.02, 'tosses');
    ok([0, 1, 2].map(r => [0, 1, 2, 3, 4, 5, 6, 7].filter(x => x % 3 === r).length).join() === '3,3,2', 'the shortcut');
    }
    return 'exact output distributions over all 2^16 bit strings: Fast Dice Roller for n = 1..40, Knuth-Yao for ' + dists + ' random integer weightings, Bernoulli for 6 values of p; average bits below H + 2 and log2 n + 2; von Neumann unbiased with 1/(p(1-p)) flips per bit';
};
