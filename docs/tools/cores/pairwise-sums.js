// BEGIN core
// Rebuilding a set of numbers from the multiset of their pairwise sums, and from their pairwise distances
// (the turnpike problem). In both, the extreme value left over must involve the next unknown point, which
// pins it down, or leaves two choices to try.
// a sorted multiset as a Map value -> count, with removal that fails cleanly when a value is missing
function bag(xs) { const m = new Map(); for (const x of xs) m.set(x, (m.get(x) || 0) + 1); return m; }
function take(m, x) { const c = m.get(x); if (!c) return false; if (c === 1) m.delete(x); else m.set(x, c - 1); return true; }
function smallest(m) { let s = Infinity; for (const k of m.keys()) if (k < s) s = k; return s; }

// every multiset V of n numbers whose n(n - 1)/2 pairwise sums v_i + v_j (i < j) are exactly S. The two
// smallest sums are v0 + v1 and v0 + v2; v1 + v2 is one of the next n - 2, so try each: that gives v0, and
// then the smallest sum not yet explained is always v0 plus the next value. O(n^3) per guess with a hash map.
function fromPairSums(S) {
    const m = S.length, n = Math.round((1 + Math.sqrt(1 + 8 * m)) / 2);
    if (n * (n - 1) / 2 !== m || n < 3) return [];
    const s = S.slice().sort((a, b) => a - b), seen = new Set(), out = [];
    for (let k = 2; k < Math.min(m, n); k++) {
        const twice = s[0] + s[1] - s[k];
        if (twice % 2 !== 0) continue;
        const v = [twice / 2], rest = bag(s);
        let okay = true;
        while (v.length < n && okay) {
            const x = smallest(rest) - v[0];
            for (const y of v) if (!take(rest, x + y)) { okay = false; break; }
            v.push(x);
        }
        if (okay && rest.size === 0 && !seen.has(v.join())) { seen.add(v.join()); out.push(v); }
    }
    return out;
}

// the turnpike problem: every set of n points with 0 as the first whose n(n - 1)/2 distances are D, up to
// mirror image. Skiena, Smith and Lemke's backtracking: the largest distance left is from the next point to
// one end or the other, so try both. Usually O(n^2 log n); exponential on rare inputs.
function turnpike(D) {
    const m = D.length, n = Math.round((1 + Math.sqrt(1 + 8 * m)) / 2);
    if (n * (n - 1) / 2 !== m) return [];
    const rest = bag(D), width = Math.max(...D), pts = [0, width], out = [];
    take(rest, width);
    const largest = () => { let s = -Infinity; for (const k of rest.keys()) if (k > s) s = k; return s; };
    const tryPlace = y => {                     // remove the distances from y to every placed point, or undo
        const used = [];
        for (const p of pts) { const d = Math.abs(y - p); if (!take(rest, d)) { used.forEach(u => rest.set(u, (rest.get(u) || 0) + 1)); return null; } used.push(d); }
        return used;
    };
    const go = () => {
        if (rest.size === 0) { out.push(pts.slice().sort((a, b) => a - b)); return; }
        const d = largest();
        for (const y of new Set([d, width - d])) {
            const used = tryPlace(y);
            if (!used) continue;
            pts.push(y); go(); pts.pop();
            used.forEach(u => rest.set(u, (rest.get(u) || 0) + 1));
        }
    };
    if (n === 1) return D.length ? [] : [[0]];
    go();
    const key = p => p.join(), mirror = p => p.map(x => width - x).reverse(), seen = new Set(), uniq = [];
    for (const p of out) { const a = key(p), b = key(mirror(p)); if (!seen.has(a) && !seen.has(b)) { seen.add(a); uniq.push(p); } }
    return uniq;
}
const pairSums = v => { const s = []; for (let i = 0; i < v.length; i++) for (let j = i + 1; j < v.length; j++) s.push(v[i] + v[j]); return s.sort((a, b) => a - b); };
const distances = p => { const s = []; for (let i = 0; i < p.length; i++) for (let j = i + 1; j < p.length; j++) s.push(Math.abs(p[i] - p[j])); return s.sort((a, b) => a - b); };
// END core
