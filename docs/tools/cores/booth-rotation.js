// BEGIN core
// Booth's algorithm (1980): the lexicographically least rotation of s in O(n),
// by running a KMP-style failure function over s + s and moving the candidate
// start k forward whenever a smaller rotation shows up.
function boothRotation(s, trace = null) {
    const t = s + s, n = t.length, f = new Array(n).fill(-1);
    let k = 0;                                    // start of the best rotation found so far
    for (let j = 1; j < n; j++) {
        const c = t[j];
        let i = f[j - k - 1];
        while (i !== -1 && c !== t[k + i + 1]) {
            if (c < t[k + i + 1]) k = j - i - 1;  // the rotation at j - i - 1 is smaller
            i = f[i];
        }
        if (c !== t[k + i + 1]) {                 // here i == -1
            if (c < t[k]) k = j;                  // a smaller first character
            f[j - k] = -1;
        } else f[j - k] = i + 1;
        if (trace) trace.push({ j, k });
    }
    return k % Math.max(s.length, 1);
}
// END core
