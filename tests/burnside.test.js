'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: enumerate every colouring and count the orbits under the group
    const orbits = (group, k, black = null) => {
        const n = group[0].length, seen = new Set(); let count = 0;
        const total = k ** n;
        for (let x = 0; x < total; x++) {
            const col = []; for (let i = 0, y = x; i < n; i++, y = Math.floor(y / k)) col.push(y % k);
            if (black !== null && col.filter(c => c === 1).length !== black) continue;
            const key = col.join('');
            if (seen.has(key)) continue;
            count++;
            for (const g of group) { const img = new Array(n); col.forEach((c, i) => img[g[i]] = c); seen.add(img.join('')); }
        }
        return count;
    };
    const isGroup = G => { const keys = new Set(G.map(g => g.join())); return G.every(a => G.every(b => keys.has(a.map(i => b[i]).join()))); };
    const cube = C.cubeFaces();
    ok(cube.length === 24 && isGroup(cube), 'the cube has 24 rotations, closed under composition');
    for (let n = 1; n <= 9; n++) for (let k = 1; k <= 3; k++) {
        if (k ** n > 20000) continue;
        const rot = C.rotations(n), dih = C.dihedral(n);
        ok(isGroup(rot) && isGroup(dih), 'groups');
        ok(Number(C.burnside(rot, k)) === orbits(rot, k) && C.necklaces(n, k) === C.burnside(rot, k), 'necklaces ' + n + ', ' + k);
        ok(Number(C.burnside(dih, k)) === orbits(dih, k), 'bracelets ' + n + ', ' + k);
    }
    for (let k = 1; k <= 4; k++) ok(Number(C.burnside(cube, k)) === orbits(cube, k), 'cube with ' + k + ' colours');
    // Polya: necklaces of 8 beads by number of black beads
    const P = C.polyaTwoColours(C.rotations(8));
    ok(P.every((c, m) => Number(c) === orbits(C.rotations(8), 2, m)), 'Polya counts by colour');
    ok(P.reduce((a, b) => a + b, 0n) === C.burnside(C.rotations(8), 2), 'Polya sums to Burnside');
    const big = C.necklaces(60, 2);
    ok(big === C.burnside(C.rotations(60), 2), 'closed form = Burnside for 60 beads');
    {
    // the post's necklaces, and the cube in three colours
    ok(C.burnside(C.rotations(4), 2) === 6n && C.burnside(C.rotations(3), 2) === 4n && C.burnside(cube, 3) === 57n && C.burnside(C.dihedral(4), 2) === 6n, 'four beads');
    }
    return 'Burnside counts of necklaces, bracelets and cube colourings match brute-force orbit counting; cube with 3 colours: ' + C.burnside(cube, 3) + '; 8-bead necklaces by black beads: ' + P.join(', ') + '; 60-bead binary necklaces: ' + big;
};
