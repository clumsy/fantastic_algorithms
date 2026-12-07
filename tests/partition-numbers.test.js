'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const N = 1500, a = C.partitions(N), b = C.partitionsDP(N);
    for (let n = 0; n <= N; n++) ok(a[n] === b[n], 'p(' + n + ')');
    ok(a[100] === 190569292n && a[200] === 3972999029388n && a[1000] === 24061467864032622473692149727991n, 'known values');
    const m = C.partitionsMod(N), m7 = C.partitionsMod(N, 7);
    for (let n = 0; n <= N; n++) ok(m[n] === Number(a[n] % BigInt(C.P)) && m7[n] === Number(a[n] % 7n), 'mod ' + n);
    // Ramanujan's congruences: p(5k + 4), p(7k + 5), p(11k + 6) are divisible by 5, 7, 11
    for (let k = 0; 11 * k + 6 <= N; k++) ok(a[5 * k + 4] % 5n === 0n && a[7 * k + 5] % 7n === 0n && a[11 * k + 6] % 11n === 0n, 'Ramanujan ' + k);
    // the asymptotic ratio tends to 1 from above, slowly
    ok(Math.abs(C.hardyRamanujan(1000) / Number(a[1000]) - 1) < 0.03, 'Hardy-Ramanujan at 1000: ' + C.hardyRamanujan(1000) / Number(a[1000]));
    const t0 = Date.now(), big = C.partitionsMod(200000), ms = Date.now() - t0;
    ok(big[200000] >= 0, 'big table');
    return 'p(n) by the pentagonal recurrence equal to the coin-change DP for n up to ' + N + '; p(100), p(200), p(1000); modulo 998244353 and 7; Ramanujan congruences mod 5, 7, 11; Hardy-Ramanujan within 3% at n = 1000; p(0..200000) mod P in ' + ms + ' ms';
};
