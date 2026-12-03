// BEGIN core
// Marsaglia and Tsang's ziggurat for standard normal samples. The curve is
// covered by 128 stacked layers of equal area; a sample picks a layer and a
// position in it, and is accepted at once if it lies in the part of the layer
// that is surely under the curve, about 97% of the time.
const ZIG = (() => {
    const N = 128, m1 = 2147483648;
    let dn = 3.442619855899, tn = dn;
    const vn = 9.91256303526217e-3;                     // area of each layer
    const kn = new Float64Array(N), wn = new Float64Array(N), fn = new Float64Array(N);
    const q = vn / Math.exp(-0.5 * dn * dn);
    kn[0] = (dn / q) * m1; kn[1] = 0;
    wn[0] = q / m1; wn[N - 1] = dn / m1;
    fn[0] = 1; fn[N - 1] = Math.exp(-0.5 * dn * dn);
    for (let i = N - 2; i >= 1; i--) {
        dn = Math.sqrt(-2 * Math.log(vn / dn + Math.exp(-0.5 * dn * dn)));
        kn[i + 1] = (dn / tn) * m1; tn = dn;
        fn[i] = Math.exp(-0.5 * dn * dn); wn[i] = dn / m1;
    }
    return { N, R: 3.442619855899, kn, wn, fn };
})();

function uniform() { return 1 - Math.random(); }               // in (0, 1]
function int32() { return (Math.random() * 4294967296) | 0; }   // a signed 32-bit integer

function zigguratNormal(stats = null) {
    const { R, kn, wn, fn } = ZIG;
    for (;;) {
        const hz = int32(), iz = int32() & 127;        // separate draws for the value and the layer
        const x = hz * wn[iz];
        if (Math.abs(hz) < kn[iz]) { if (stats) stats.fast++; return x; }
        if (stats) stats.slow++;
        if (iz === 0) {                                // the tail beyond R: Marsaglia's exact method
            let t, y;
            do { t = -Math.log(uniform()) / R; y = -Math.log(uniform()); } while (y + y < t * t);
            return hz > 0 ? R + t : -R - t;
        }
        // the sliver between the inner rectangle and the curve: test against the curve itself
        if (fn[iz] + uniform() * (fn[iz - 1] - fn[iz]) < Math.exp(-0.5 * x * x)) return x;
    }
}

function boxMuller() {                                 // the textbook method, for comparison
    return Math.sqrt(-2 * Math.log(uniform())) * Math.cos(2 * Math.PI * Math.random());
}
// END core
