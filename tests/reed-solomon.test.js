'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // field sanity: every nonzero element has an inverse, and a = 2 generates all 255 of them
    for (let a = 1; a < 256; a++) ok(C.gfMul(a, C.gfInv(a)) === 1, 'inverse ' + a);
    ok(new Set(Array.from({ length: 255 }, (_, i) => C.gfPow(2, i))).size === 255, 'primitive');
    let corrected = 0, detected = 0, miscorrected = 0, over = 0;
    for (let t = 0; t < 1500; t++) {
        const nsym = 2 * (1 + R(16)), k = 1 + R(255 - nsym), msg = Array.from({ length: k }, () => R(256)), cw = C.rsEncode(msg, nsym);
        ok(cw.slice(0, k).join() === msg.join() && C.syndromes(cw, nsym).every(x => x === 0), 'codeword');
        // up to nsym / 2 errors anywhere are corrected exactly
        const ne = R(nsym / 2 + 1), bad = cw.slice(), where = new Set();
        while (where.size < ne) where.add(R(cw.length));
        for (const p of where) bad[p] ^= 1 + R(255);
        const d = C.rsDecode(bad, nsym);
        ok(d.ok && d.msg.join() === msg.join() && d.errors.join() === [...where].sort((a, b) => a - b).join(), 'correct ' + ne + ' of ' + nsym);
        corrected++;
        // more errors than that: usually reported, rarely miscorrected to another codeword
        const bad2 = cw.slice(), w2 = new Set(); while (w2.size < Math.min(cw.length, nsym / 2 + 1 + R(3))) w2.add(R(cw.length));
        for (const p of w2) bad2[p] ^= 1 + R(255);
        const d2 = C.rsDecode(bad2, nsym); over++;
        if (!d2.ok) detected++; else if (d2.msg.join() !== msg.join()) miscorrected++;
        // erasures: up to nsym known-bad positions are filled in
        const ers = new Set(); while (ers.size < Math.min(cw.length, 1 + R(nsym))) ers.add(R(cw.length));
        const garbled = cw.slice(); for (const p of ers) garbled[p] = R(256);
        ok(C.rsFillErasures(garbled, nsym, [...ers]).join() === cw.join(), 'erasures');
    }
    // the Berlekamp-Massey here agrees with a direct check: the locator's roots are exactly the error positions
    const msg = Array.from('Reed-Solomon').map(c => c.charCodeAt(0)), cw = C.rsEncode(msg, 10), bad = cw.slice();
    bad[0] ^= 0x55; bad[5] ^= 0x10; bad[11] ^= 0xff; bad[18] ^= 1; bad[21] ^= 7;
    const d = C.rsDecode(bad, 10);
    ok(d.ok && String.fromCharCode(...d.msg) === 'Reed-Solomon' && d.errors.join() === '0,5,11,18,21', 'five of ten');
    {
    // the post's four points: only the line 3, 5, 7, 9 has three of the points 3, 5, 1, 9
    const pts4 = [3, 5, 1, 9], best = []; for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) { const st = (pts4[b] - pts4[a]) / (b - a), h = [0, 1, 2, 3].map(x => pts4[a] + st * (x - a)); best.push((a + 1) + '' + (b + 1) + ':' + h.filter((v, i) => Math.abs(v - pts4[i]) < 1e-9).length); }
    ok(best.join() === '12:3,13:2,14:3,23:2,24:3,34:2', 'four points ' + best);
    }
    return 'GF(256) checks passed; on ' + corrected + ' random blocks with 2 to 32 check bytes every pattern of up to half that many byte errors was corrected, at the right positions; with more errors the decoder reported failure ' + detected + ' times out of ' + over + ' and returned a wrong message ' + miscorrected + ' times; up to as many erasures as check bytes were always filled in; 5 errors in "Reed-Solomon" with 10 check bytes were found and fixed';
};
