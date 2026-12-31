'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's small generator, twice a step, and the unfair die
    let sx = 0; const small = []; for (let i = 0; i < 16; i++) { small.push(sx); sx = (5 * sx + 3) % 16; } ok(small.join() === '0,3,2,13,4,7,6,1,8,11,10,5,12,15,14,9' && sx === 0, 'times five plus three');
    const twice = C.lcgJump(5n, 3n, 1n << 32n, 2n); ok([25n, 18n].every(v => JSON.stringify(Object.values(twice).map(String)).includes(String(v))), 'two steps at once');
    const take = (g, n) => Array.from({ length: n }, () => g());
    // reference outputs from the authors' code
    ok(take(C.lcg32(0), 2).join() === '1013904223,1196435762', 'Numerical Recipes LCG');
    ok(C.xorshift32(2463534242)() === 723471715, "Marsaglia's xorshift32 example");
    ok(take(C.pcg32(42, 54n), 3).map(v => v.toString(16)).join() === 'a15c02b7,7b47f409,ba1d3330', 'pcg32-demo');
    const xs = C.xoshiro128ss(0); xs.state.set([1, 2, 3, 4]);
    ok(take(xs, 5).join() === '11520,0,5927040,70819200,2031721883', 'xoshiro128** reference');
    // LCG: bit k of the state has period 2^(k+1); the full state has period 2^32 when Hull-Dobell holds
    const l = C.lcg32(12345), seq = take(l, 4096);
    for (let k = 0; k < 11; k++) { const p = 2 ** (k + 1); for (let i = 0; i + p < 4096; i++) ok((seq[i] >>> k & 1) === (seq[i + p] >>> k & 1), 'low-bit period ' + k); }
    ok(seq.map(x => x & 1).join('').startsWith('0101') || seq.map(x => x & 1).join('').startsWith('1010'), 'lowest bit alternates');
    for (let k = 1; k <= 12; k++) for (let t = 0; t < 40; t++) {        // brute-force periods modulo 2^k
        const m = 2 ** k, a = R(m), c = R(m); let x = 0, steps = 0; const seen = new Map();
        while (!seen.has(x)) { seen.set(x, steps++); x = (a * x + c) % m; }
        ok((steps - seen.get(x) === m) === C.lcgFullPeriod(a, c, k), 'Hull-Dobell ' + [a, c, k]);
    }
    // jump-ahead matches stepping
    for (let t = 0; t < 300; t++) {
        const n = R(5000), g = C.lcg32(t); let x = t >>> 0; for (let i = 0; i < n; i++) x = g();
        const [A, Cc] = C.lcgJump(1664525, 1013904223, 4294967296, n);
        ok(Number((A * BigInt(t >>> 0) + Cc) % 4294967296n) === x, 'jump ' + n);
    }
    const [A1, C1] = C.lcgJump(1664525, 1013904223, 4294967296, 4294967296n); ok(A1 === 1n && C1 === 0n, 'full period 2^32 is the identity');
    // RANDU's triples lie on planes: 9 x_k - 6 x_{k+1} + x_{k+2} = 0 mod 2^31
    const ru = C.randu(1), r3 = take(ru, 30000).map(v => v >>> 1);
    for (let i = 0; i + 2 < r3.length; i++) ok(((9 * r3[i] - 6 * r3[i + 1] + r3[i + 2]) % 2147483648 + 2147483648) % 2147483648 === 0, 'RANDU plane');
    const planes = new Set(); for (let i = 0; i + 2 < r3.length; i++) planes.add(Math.round((9 * r3[i] - 6 * r3[i + 1] + r3[i + 2]) / 2147483648));
    ok(planes.size <= 15, 'at most 15 planes ' + planes.size);
    // serial tests: the bad generators fail where expected, the good ones pass everywhere
    const zs = {};
    for (const [name, mk] of [['lcg', () => C.lcg32(1)], ['randu', () => C.randu(1)], ['xorshift', () => C.xorshift32(1)], ['xoshiro', () => C.xoshiro128ss(1)], ['pcg', () => C.pcg32(1)], ['splitmix', () => C.splitmix32(1)]]) {
        zs[name] = [C.serialChiSquare(mk(), 600000, 3, 4, 28).z, C.serialChiSquare(mk(), 300000, 2, 4, 0).z, C.serialChiSquare(mk(), 300000, 1, 8, 0).z];
    }
    for (const g of ['xorshift', 'xoshiro', 'pcg', 'splitmix']) zs[g].forEach(z => ok(Math.abs(z) < 5, g + ' passes ' + zs[g]));
    ok(zs.randu[0] > 100, 'RANDU fails on triples of high bits ' + zs.randu);
    ok(zs.lcg[1] > 100 && Math.abs(zs.lcg[0]) < 5, 'the LCG fails only on low bits ' + zs.lcg);
    // linear complexity: xorshift32's bits satisfy a recurrence of order 32; the scrambled ones look random
    for (const b of [0, 13, 31]) ok(C.linearComplexity(C.bitStream(C.xorshift32(7), b, 600)) === 32, 'xorshift is linear');
    ok(C.linearComplexity(C.bitStream(C.lcg32(7), 0, 600)) <= 2, 'LCG low bit');
    for (const b of [0, 31]) { const L = C.linearComplexity(C.bitStream(C.xoshiro128ss(7), b, 600)); ok(Math.abs(L - 300) < 10, 'xoshiro bits look random ' + L); }
    for (let t = 0; t < 50; t++) { const bits = Uint8Array.from({ length: 64 }, () => R(2)); let L = C.linearComplexity(bits); ok(L >= 20 && L <= 44, 'random bits ' + L); }
    // ... but xoshiro is still linear inside: four outputs give away the state and every later output
    let recovered = 0;
    for (let t = 0; t < 40; t++) {
        const g = C.xoshiro128ss(1000 + t), out = take(g, 4), st = C.xoshiroRecover(out);
        ok(st !== null, 'solvable');
        const h = C.xoshiroFromState(st); ok(take(h, 4).join() === out.join(), 'reproduces the seen outputs');
        ok(take(h, 1000).join() === take(g, 1000).join(), 'predicts the next 1,000'); recovered++;
    }
    // bounded integers: Lemire's method is exactly uniform; x % n has the computed bias
    for (let t = 0; t < 20000; t++) { const x = (R(65536) * 65536 + R(65536)) >>> 0, n = 1 + R(2 ** 31); ok(C.mulhi32(x, n) === Number((BigInt(x) * BigInt(n)) >> 32n), 'mulhi32'); }
    for (const n of [1, 3, 6, 10, 1000, 3e9, 4294967296]) { const g = C.xoshiro128ss(n % 97); for (let i = 0; i < 50000; i++) { const v = C.boundedInt(g, n); ok(Number.isInteger(v) && v >= 0 && v < n, 'in range ' + n); } }
    // exact uniformity for a 4-bit toy version of Lemire's rule, checked over every input
    for (let n = 1; n <= 16; n++) { const cnt = new Array(n).fill(0); for (let x = 0; x < 16; x++) { const l = (x * n) & 15; if (l < (16 - n) % n) continue; cnt[(x * n) >> 4]++; } ok(cnt.every(v => v === cnt[0]), 'toy Lemire uniform ' + n); }
    ok(Math.abs(C.moduloBias(3e9) - 2) < 1e-9 && C.moduloBias(256) === 1, 'modulo bias');
    const gb = C.xoshiro128ss(9); let lowB = 0; for (let i = 0; i < 300000; i++) if (C.boundedInt(gb, 3e9) < 1294967296) lowB++;
    ok(Math.abs(lowB / 300000 - 1294967296 / 3e9) < 0.005, 'Lemire unbiased ' + lowB / 300000);
    // doubles: in [0, 1), mean 1/2
    const gd = C.xoshiro128ss(3); let sum = 0, mn = 1, mx = 0; for (let i = 0; i < 200000; i++) { const u = C.toDouble(gd); sum += u; mn = Math.min(mn, u); mx = Math.max(mx, u); }
    ok(mn >= 0 && mx < 1 && Math.abs(sum / 200000 - 0.5) < 0.003, 'doubles');
    // biased modulo for real: x % 3e9 hits [0, 1.29e9) twice as often
    const gm = C.xoshiro128ss(4); let lowM = 0; for (let i = 0; i < 300000; i++) if (gm() % 3e9 < 1294967296) lowM++;
    ok(lowM / 300000 > 0.55, 'modulo bias shows ' + lowM / 300000);
    const fmt = a => a.map(z => z.toFixed(0)).join(', ');
    return 'reference outputs of the NR LCG, xorshift32, PCG32 and xoshiro128** matched; the LCG low bits had periods 2, 4, 8, ...; Hull-Dobell matched brute force; jump-ahead matched stepping; RANDU triples lay on ' + planes.size + ' planes; serial test z-scores (high-bit triples, low-bit pairs, low byte): RANDU ' + fmt(zs.randu) + ', LCG ' + fmt(zs.lcg) + ', xorshift ' + fmt(zs.xorshift) + ', xoshiro ' + fmt(zs.xoshiro) + ', PCG ' + fmt(zs.pcg) + '; xorshift bits had linear complexity 32; four xoshiro128** outputs recovered the state and predicted the next 1,000 in ' + recovered + ' of 40 runs; x % 3e9 put ' + (100 * lowM / 300000).toFixed(1) + '% of draws in the lowest 43% of the range, Lemire\'s method ' + (100 * lowB / 300000).toFixed(1) + '%';
};
