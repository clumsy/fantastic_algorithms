'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // Pell: x^2 - n y^2 = 1, smallest, for every non-square n up to 200; minimality checked where y is small
    let pells = 0, minimal = 0;
    for (let n = 2; n <= 200; n++) {
        const r = Math.round(Math.sqrt(n)); if (r * r === n) continue;
        const [x, y] = C.pell(n), N = BigInt(n);
        ok(x * x - N * y * y === 1n, 'Pell ' + n);
        if (y < 200000n) { for (let yy = 1; yy < Number(y); yy++) { const s = Math.round(Math.sqrt(1 + n * yy * yy)); ok(s * s !== 1 + n * yy * yy, 'smaller solution for ' + n); } minimal++; }
        pells++;
    }
    const [x61, y61] = C.pell(61);
    ok(x61 === 1766319049n && y61 === 226153980n, '61');
    // every solution is a power of the smallest; and x^2 - n y^2 = -1 exactly for odd periods
    for (let n = 2; n <= 60; n++) {
        const r = Math.round(Math.sqrt(n)); if (r * r === n) continue;
        const f = C.pell(n), N = BigInt(n);
        for (let k = 1; k <= 4; k++) { const [x, y] = C.pellPower(n, f, k); ok(x * x - N * y * y === 1n, 'power ' + n); }
        const sols = []; for (let y = 1; y <= 3000; y++) { const x = Math.round(Math.sqrt(1 + n * y * y)); if (x * x === 1 + n * y * y) sols.push(y); }
        const powers = []; for (let k = 1; ; k++) { const [, y] = C.pellPower(n, f, k); if (y > 3000n) break; powers.push(Number(y)); }
        ok(sols.join() === powers.join(), 'all solutions are powers, n = ' + n);
        const neg = C.negativePell(n), odd = C.sqrtCF(n).period.length % 2 === 1;
        let any = false; for (let y = 1; y <= 3000 && !any; y++) { const x = Math.round(Math.sqrt(n * y * y - 1)); if (x * x === n * y * y - 1) any = true; }
        ok((neg !== null) === odd && (!neg || neg[0] * neg[0] - N * neg[1] * neg[1] === -1n), 'negative Pell ' + n);
        if (any) ok(neg !== null, 'negative Pell found when brute force finds one, n = ' + n);
    }
    ok(C.sqrtCF(2).period.join() === '2' && C.sqrtCF(7).period.join() === '1,1,1,4' && C.sqrtCF(61).period.length === 11, 'periods');
    {
    // the post's terraces: 2, 7, 60 and 61, the pattern of the root of 7, and the way to the next answer
    ok([2, 7, 60, 61].map(n => C.pell(n).join('/')).join() === '3/2,8/3,31/4,1766319049/226153980' && 12 * 12 * 2 + 1 === 17 * 17, 'terraces');
    let xy = [8n, 3n]; const nx = () => (xy = [8n * xy[0] + 21n * xy[1], 3n * xy[0] + 8n * xy[1]]).join('/'); ok(nx() === '127/48' && nx() === '2024/765' && C.pellPower(7, C.pell(7), 3).join('/') === '2024/765' && C.pell(991)[0].toString().length === 30, 'the others');
    }
    return 'Pell solved for ' + pells +
        ' n up to 200, ' + minimal + ' checked smallest by search; n = 61 gives x = 1766319049; for n up to 60, every solution with y up to 3000 is a power of the smallest, and x^2 - n y^2 = -1 is solvable exactly when the period is odd';
};
