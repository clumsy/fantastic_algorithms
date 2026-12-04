// BEGIN core
// Which positions of the 15 puzzle can be solved? A move slides a tile into the blank. Read
// the tiles row by row, ignoring the blank: on a board of odd width every move keeps the
// parity of the number of inversions; on an even width, a vertical move changes it and also
// changes the blank's row. So a position is solvable exactly when
//   odd width:  inversions are even;
//   even width: inversions + (row of the blank, counted from the bottom, starting at 1) is odd
// (for the usual goal with the blank in the bottom right). Exactly half of all positions qualify.
function inversions(tiles) {                      // tiles: the board read row by row, 0 = blank
    const t = tiles.filter(x => x !== 0); let inv = 0;
    for (let i = 0; i < t.length; i++) for (let j = i + 1; j < t.length; j++) if (t[i] > t[j]) inv++;
    return inv;
}

function solvable(tiles, w) {
    const inv = inversions(tiles), h = tiles.length / w;
    if (w % 2) return inv % 2 === 0;
    const rowFromBottom = h - Math.floor(tiles.indexOf(0) / w);
    return (inv + rowFromBottom) % 2 === 1;
}

function goal(w, h) { return [...Array.from({ length: w * h - 1 }, (_, i) => i + 1), 0]; }

// a random solvable position: a random permutation, fixed by swapping two tiles if needed
function randomSolvable(w, h) {
    const t = goal(w, h);
    for (let i = t.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [t[i], t[j]] = [t[j], t[i]]; }
    if (!solvable(t, w)) { const a = t.findIndex(x => x !== 0), b = t.findIndex((x, i) => x !== 0 && i > a); [t[a], t[b]] = [t[b], t[a]]; }
    return t;
}

// breadth-first search over positions, for testing small boards
function reachable(start, w) {
    const key = t => t.join(','), seen = new Set([key(start)]), q = [start], h = start.length / w;
    for (let i = 0; i < q.length; i++) {
        const t = q[i], z = t.indexOf(0), r = Math.floor(z / w), c = z % w;
        for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
            const rr = r + dr, cc = c + dc; if (rr < 0 || cc < 0 || rr >= h || cc >= w) continue;
            const u = t.slice(); u[z] = u[rr * w + cc]; u[rr * w + cc] = 0;
            const k = key(u); if (!seen.has(k)) { seen.add(k); q.push(u); }
        }
    }
    return seen;
}
// END core
