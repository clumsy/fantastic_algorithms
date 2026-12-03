// BEGIN core
// The Burrows-Wheeler transform: sort all rotations of s + "$" and keep the last
// column. Equal contexts end up together, so the output has long runs of the same
// character, and the transform is invertible from that column alone.
const SENTINEL = '\u0000';                        // smaller than every other character

function bwt(s) {                                 // sorted cyclic shifts by prefix doubling
    const t = s + SENTINEL, n = t.length;
    const idx = Array.from({ length: n }, (_, i) => i);
    let rank = Array.from(t, c => c.charCodeAt(0)), tmp = new Array(n);
    for (let k = 1; ; k *= 2) {
        const key = i => rank[i] * (n + 70000) + rank[(i + k) % n];
        idx.sort((a, b) => key(a) - key(b));
        tmp[idx[0]] = 0;
        for (let i = 1; i < n; i++) tmp[idx[i]] = tmp[idx[i - 1]] + (key(idx[i]) !== key(idx[i - 1]) ? 1 : 0);
        rank = tmp.slice();
        if (rank[idx[n - 1]] === n - 1 || k >= n) break;
    }
    return idx.map(i => t[(i + n - 1) % n]).join('');
}

// invert with the LF mapping: the i-th occurrence of c in the last column is the
// i-th occurrence of c in the first column, which is the last column sorted
function inverseBwt(L) {
    const n = L.length, counts = new Map();
    for (const c of L) counts.set(c, (counts.get(c) || 0) + 1);
    const starts = new Map(); let sum = 0;
    for (const c of [...counts.keys()].sort()) { starts.set(c, sum); sum += counts.get(c); }
    const seen = new Map(), LF = new Array(n);
    for (let i = 0; i < n; i++) { const c = L[i], k = seen.get(c) || 0; LF[i] = starts.get(c) + k; seen.set(c, k + 1); }
    let row = 0; const out = [];                  // row 0 is the rotation starting with the sentinel
    for (let k = 0; k < n - 1; k++) { out.push(L[row]); row = LF[row]; }
    return out.reverse().join('');
}

// move-to-front: runs of one character become runs of zeros
function moveToFront(s) {
    const table = [...new Set([...s])].sort(), out = [];
    for (const c of s) { const i = table.indexOf(c); out.push(i); table.splice(i, 1); table.unshift(c); }
    return out;
}

function runs(s) { let r = 0; for (let i = 0; i < s.length; i++) if (i === 0 || s[i] !== s[i - 1]) r++; return r; }
// END core
