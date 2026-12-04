// BEGIN core
// Hirschberg's algorithm: an optimal alignment of two strings (here for edit distance:
// insert, delete and substitute each cost 1) in O(mn) time and O(n) space. The table's
// last row, for one prefix against the other string, needs only two rows of memory.
// Run it forwards on the top half and backwards on the bottom half; where their sum is
// smallest, the optimal path crosses the middle row. Recurse on the two pieces.
function lastRow(a, b) {                          // edit distances of all of a against b[0..j), j = 0..n
    let prev = Array.from({ length: b.length + 1 }, (_, j) => j), cur = new Array(b.length + 1);
    for (let i = 1; i <= a.length; i++) {
        cur[0] = i;
        for (let j = 1; j <= b.length; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        [prev, cur] = [cur, prev];
    }
    return prev;
}

const rev = s => s.split('').reverse().join('');

// the alignment as pairs [x, y]: x from a or '-', y from b or '-'
function hirschberg(a, b, onSplit = null, r0 = 0, c0 = 0) {
    if (!a.length) return b.split('').map(y => ['-', y]);
    if (!b.length) return a.split('').map(x => [x, '-']);
    if (a.length === 1) {                         // one character: match it where it fits, if anywhere
        const k = b.indexOf(a), at = k >= 0 ? k : 0, out = [];
        for (let j = 0; j < b.length; j++) out.push(j === at ? [a, b[j]] : ['-', b[j]]);
        return out;
    }
    const mid = a.length >> 1;
    const F = lastRow(a.slice(0, mid), b), B = lastRow(rev(a.slice(mid)), rev(b));
    let k = 0;
    for (let j = 1; j <= b.length; j++) if (F[j] + B[b.length - j] < F[k] + B[b.length - k]) k = j;
    if (onSplit) onSplit({ r0, r1: r0 + a.length, c0, c1: c0 + b.length, mid: r0 + mid, k: c0 + k, cost: F[k] + B[b.length - k] });
    return [...hirschberg(a.slice(0, mid), b.slice(0, k), onSplit, r0, c0), ...hirschberg(a.slice(mid), b.slice(k), onSplit, r0 + mid, c0 + k)];
}

function alignmentCost(pairs) { return pairs.reduce((s, [x, y]) => s + (x === y ? 0 : 1), 0); }

function editTable(a, b) {                        // the full (m + 1) x (n + 1) table, for comparison
    const D = Array.from({ length: a.length + 1 }, (_, i) => Array.from({ length: b.length + 1 }, (_, j) => i ? (j ? 0 : i) : j));
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
        D[i][j] = Math.min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return D;
}
// END core
