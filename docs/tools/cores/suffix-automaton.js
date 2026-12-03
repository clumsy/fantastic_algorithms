// BEGIN core
// Suffix automaton (Blumer et al., 1985): the smallest automaton accepting every
// substring of s. Each state is a class of substrings with the same set of end
// positions; len is the longest of them, link points to the state of the longest
// suffix in a different class. Built online in O(n) states and transitions.
function suffixAutomaton(s) {
    const len = [0], link = [-1], next = [new Map()], cnt = [0];
    let last = 0;
    for (const c of s) {
        const cur = len.length;
        len.push(len[last] + 1); link.push(-1); next.push(new Map()); cnt.push(1);
        let p = last;
        while (p !== -1 && !next[p].has(c)) { next[p].set(c, cur); p = link[p]; }
        if (p === -1) link[cur] = 0;
        else {
            const q = next[p].get(c);
            if (len[p] + 1 === len[q]) link[cur] = q;
            else {                                // split q: a clone keeps the shorter strings
                const clone = len.length;
                len.push(len[p] + 1); link.push(link[q]); next.push(new Map(next[q])); cnt.push(0);
                while (p !== -1 && next[p].get(c) === q) { next[p].set(c, clone); p = link[p]; }
                link[q] = link[cur] = clone;
            }
        }
        last = cur;
    }
    // occurrence counts: each prefix ends once; pass the counts up the suffix links, longest first
    const order = len.map((_, i) => i).sort((a, b) => len[b] - len[a]);
    for (const v of order) if (link[v] > 0) cnt[link[v]] += cnt[v];
    return { len, link, next, cnt, last };
}

function distinctSubstrings(sam) {               // each state holds len[v] - len[link[v]] of them
    let total = 0;
    for (let v = 1; v < sam.len.length; v++) total += sam.len[v] - sam.len[sam.link[v]];
    return total;
}

function occurrences(sam, p) {                    // how many times p occurs in s (0 if never)
    let v = 0;
    for (const c of p) { v = sam.next[v].get(c); if (v === undefined) return 0; }
    return p.length ? sam.cnt[v] : 0;
}

// longest common substring of s (the automaton's string) and t: walk t through the
// automaton, falling back along suffix links on a mismatch, as in Aho-Corasick
function longestCommonSubstring(sam, t) {
    let v = 0, l = 0, best = 0, bestEnd = 0;
    for (let i = 0; i < t.length; i++) {
        const c = t[i];
        while (v !== 0 && !sam.next[v].has(c)) { v = sam.link[v]; l = sam.len[v]; }
        if (sam.next[v].has(c)) { v = sam.next[v].get(c); l++; }
        if (l > best) { best = l; bestEnd = i + 1; }
    }
    return t.slice(bestEnd - best, bestEnd);
}

function transitionCount(sam) { return sam.next.reduce((s, m) => s + m.size, 0); }
// END core
