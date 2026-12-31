'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's four fingerprints of two digits, and a wrong piece
    const join = (a, b) => (a * 31 + b) % 100; ok(join(12, 47) === 19 && join(33, 80) === 3 && join(19, 3) === 92 && join(34, 80) === 34 && join(19, 34) === 23 && 20 * 32 === 640, 'four pieces');
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));
    const fromHex = h => Uint8Array.from(h.match(/../g) || [], x => parseInt(x, 16));
    // Certificate Transparency's reference inputs and roots (from the RFC 6962 reference test data)
    const ct = ['', '00', '10', '2021', '3031', '40414243', '5051525354555657', '606162636465666768696a6b6c6d6e6f'].map(fromHex);
    ok(C.hex(C.merkleRoot([])) === 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'empty');
    ok(C.hex(C.merkleRoot(ct.slice(0, 1))) === '6e340b9cffb37a989ca544e6bb780a2c78901d3fb33738768511a30617afa01d', 'one leaf');
    ok(C.hex(C.merkleRoot(ct)) === '5dc9da79a70659a9ad559cb701ded9a2ab9d823aad2f4960cfe370eff4604328', 'eight leaves');
    // an independent bottom-up construction (pair up, carry an odd node up a level) gives the same roots
    const bottomUp = L => { if (!L.length) return C.sha256(new Uint8Array(0)); let lv = L.map(C.leafHash); while (lv.length > 1) { const nx = []; for (let i = 0; i < lv.length; i += 2) nx.push(i + 1 < lv.length ? C.nodeHash(lv[i], lv[i + 1]) : lv[i]); lv = nx; } return lv[0]; };
    let proofs = 0, tampered = 0, maxLen = 0;
    for (let n = 1; n <= 40; n++) {
        const L = Array.from({ length: n }, () => bytes(R(20))), root = C.merkleRoot(L);
        ok(C.equalBytes(root, bottomUp(L)), 'bottom-up equals recursive, n = ' + n);
        for (let i = 0; i < n; i++) {
            const p = C.inclusionProof(L, i);
            maxLen = Math.max(maxLen, p.length);
            ok(p.length <= Math.ceil(Math.log2(n)) && C.verifyInclusion(L[i], i, n, p, root), 'inclusion ' + n + ' ' + i);
            proofs++;
            // tampering: a changed leaf, a wrong index, a changed proof hash, a truncated proof all fail
            const bad = Uint8Array.from(L[i]); bad.length ? bad[0] ^= 1 : 0;
            if (bad.length) { ok(!C.verifyInclusion(bad, i, n, p, root), 'changed leaf'); tampered++; }
            if (n > 1) { ok(!C.verifyInclusion(L[i], (i + 1) % n, n, p, root) || C.equalBytes(L[i], L[(i + 1) % n]), 'wrong index'); tampered++; }
            if (p.length) { const q = p.map(x => Uint8Array.from(x)); q[R(q.length)][R(32)] ^= 1; ok(!C.verifyInclusion(L[i], i, n, q, root), 'changed proof'); ok(!C.verifyInclusion(L[i], i, n, p.slice(1), root), 'truncated'); tampered += 2; }
        }
        for (let m = 1; m <= n; m++) {
            const old = C.merkleRoot(L.slice(0, m)), p = C.consistencyProof(L, m);
            ok(C.verifyConsistency(m, n, p, old, root), 'consistency ' + m + ' ' + n);
            proofs++;
            if (m < n) {
                const forked = L.slice(); forked[R(m)] = bytes(3);   // rewrite history inside the old prefix
                const fakeOld = C.merkleRoot(forked.slice(0, m));
                ok(!C.verifyConsistency(m, n, p, fakeOld, root), 'rewritten history passes'); tampered++;
            }
        }
    }
    // a big tree: 100,000 leaves, proofs of 17 hashes
    const big = Array.from({ length: 100000 }, (_, i) => C.utf8('leaf ' + i)), t0 = Date.now(), br = C.merkleRoot(big), ms = Date.now() - t0;
    const pi = C.inclusionProof(big, 31337);
    ok(pi.length === 17 && C.verifyInclusion(big[31337], 31337, big.length, pi, br), 'big tree');
    return 'Certificate Transparency reference roots for 0, 1 and 8 leaves; recursive and bottom-up roots agree for 1..40 leaves; ' + proofs + ' inclusion and consistency proofs verify, at most ' + maxLen + ' hashes each, and ' + tampered + ' tampered ones fail (changed leaf, wrong index, changed or truncated proof, rewritten history); 100,000 leaves hashed in ' + ms + ' ms with 17-hash proofs';
};
