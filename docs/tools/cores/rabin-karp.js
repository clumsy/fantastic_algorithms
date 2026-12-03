// BEGIN core
// Rabin-Karp: compare a rolling hash of every window of the text with the
// pattern's hash, and check characters only when the hashes agree. The hash is
// a polynomial in a random base modulo a prime, updated in O(1) per shift.
const RK_MOD = 2147483647;                        // 2^31 - 1, a prime

function mulMod(a, b) {                          // a * b mod RK_MOD without losing bits in doubles
    return Number((BigInt(a) * BigInt(b)) % 2147483647n);
}
function mulModFast(a, b) {                      // the same, splitting b into 16-bit halves
    const hi = Math.floor(b / 65536), lo = b % 65536;
    return ((a * hi % RK_MOD) * 65536 + a * lo) % RK_MOD;
}

function rabinKarp(text, pat, base = 1 + Math.floor(Math.random() * (RK_MOD - 2)), stats = null) {
    const n = text.length, m = pat.length, out = [];
    if (m === 0 || m > n) return out;
    let hp = 0, ht = 0, top = 1;                  // top = base^(m-1)
    for (let i = 0; i < m; i++) {
        hp = (mulModFast(hp, base) + pat.charCodeAt(i)) % RK_MOD;
        ht = (mulModFast(ht, base) + text.charCodeAt(i)) % RK_MOD;
        if (i) top = mulModFast(top, base);
    }
    for (let s = 0; ; s++) {
        if (ht === hp) {                          // candidate: confirm, so a collision can't give a wrong answer
            if (stats) stats.checks++;
            if (text.startsWith(pat, s)) out.push(s); else if (stats) stats.collisions++;
        }
        if (s + m >= n) break;
        // drop text[s], shift, add text[s + m]
        ht = (ht - mulModFast(text.charCodeAt(s), top) + RK_MOD) % RK_MOD;
        ht = (mulModFast(ht, base) + text.charCodeAt(s + m)) % RK_MOD;
    }
    return out;
}

// the same rolling hash finds a repeated substring of length L in one pass
function repeatedSubstring(text, L, base = 1 + Math.floor(Math.random() * (RK_MOD - 2))) {
    if (L === 0 || L > text.length) return -1;
    const seen = new Map();
    let h = 0, top = 1;
    for (let i = 0; i < L; i++) { h = (mulModFast(h, base) + text.charCodeAt(i)) % RK_MOD; if (i) top = mulModFast(top, base); }
    for (let s = 0; ; s++) {
        const prev = seen.get(h);
        if (prev !== undefined) for (const p of prev) if (text.substr(p, L) === text.substr(s, L)) return p;
        if (prev) prev.push(s); else seen.set(h, [s]);
        if (s + L >= text.length) return -1;
        h = (h - mulModFast(text.charCodeAt(s), top) + RK_MOD) % RK_MOD;
        h = (mulModFast(h, base) + text.charCodeAt(s + L)) % RK_MOD;
    }
}
// END core
