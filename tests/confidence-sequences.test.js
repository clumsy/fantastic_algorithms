'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = () => (R(1 << 30) + 0.5) / (1 << 30);
    const T = 600, S = 150;
    let csMiss = 0, cltMiss = 0, widthCS = 0, widthCLT = 0;
    for (let s = 0; s < S; s++) {
        const p = [0.1, 0.5, 0.8][s % 3], kind = Math.floor(s / 3) % 2;     // 1: coin flips, 0: uniform values around p
        const cs = new C.BettingCS(0.05, 101);
        let sum = 0, sq = 0, csOut = false, cltOut = false;
        for (let t = 1; t <= T; t++) {
            const x = kind ? (rnd() < p ? 1 : 0) : Math.min(1, Math.max(0, p + (rnd() - 0.5) * 2 * Math.min(p, 1 - p)));
            cs.push(x); sum += x; sq += x * x;
            if (t % 10 === 0) {                     // look every 10 values, as an impatient experimenter would
                const [a, b] = cs.interval(); if (p < a || p > b) csOut = true;
                if (t >= 30) { const [c, d] = C.cltInterval(sum, sq, t); if (p < c || p > d) cltOut = true; }
            }
        }
        if (csOut) csMiss++; if (cltOut) cltMiss++;
        const [a, b] = cs.interval(), [c, d] = C.cltInterval(sum, sq, T); widthCS += b - a; widthCLT += d - c;
    }
    ok(csMiss / S <= 0.05 + 3 * Math.sqrt(0.05 * 0.95 / S), 'confidence sequence ever misses ' + csMiss / S);
    ok(cltMiss / S > 0.15, 'peeking at the fixed interval misses often: ' + cltMiss / S);
    const f = x => (100 * x).toFixed(1) + '%';
    return S + ' streams of ' + T + ' values in [0, 1], checked every 10: the 95% confidence sequence ever missed the mean in ' + f(csMiss / S) + ' of them, the fixed 95% interval in ' + f(cltMiss / S) +
        '; at the end the sequence was ' + (widthCS / widthCLT).toFixed(2) + ' times as wide';
    {
        // the post's gambler: half of the money on heads, 11 tosses with one tail
        let money = 1; const way = [...'HHHTHHHHHHH'].map(f => (money *= f === 'H' ? 1.5 : 0.5).toFixed(2)); ok([0, 1, 2, 3, 7, 8, 9, 10].map(k => way[k]).join() === '1.50,2.25,3.38,1.69,8.54,12.81,19.22,28.83', 'the gambler ' + way);
    }
};
