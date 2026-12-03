// BEGIN core
// Eertree (palindromic tree, Rubinchik and Shur): one node per distinct
// palindromic substring, built online in O(n). Two roots: length -1 and 0.
// Each node has edges "wrap with character c" and a suffix link to its longest
// proper palindromic suffix.
class Eertree {
    constructor() {
        this.len = [-1, 0]; this.link = [0, 0]; this.next = [new Map(), new Map()];
        this.count = [0, 0];       // how many times each palindrome ends a prefix (as the longest suffix palindrome)
        this.s = []; this.last = 1;            // characters so far, as an array: indexing a string built by += is slow
    }
    // walk suffix links from v until s[i - len - 1] == s[i], so the palindrome can be wrapped
    climb(v, i) { while (true) { const L = this.len[v], j = i - L - 1; if (j >= 0 && this.s[j] === this.s[i]) return v; v = this.link[v]; } }

    add(c) {
        this.s.push(c);
        const i = this.s.length - 1;
        const cur = this.climb(this.last, i);
        if (this.next[cur].has(c)) { this.last = this.next[cur].get(c); this.count[this.last]++; return false; }
        const node = this.len.length;
        this.len.push(this.len[cur] + 2);
        this.next.push(new Map());
        this.count.push(1);
        // its suffix link: the next wrappable palindrome below cur, wrapped with c
        this.link.push(this.len[node] === 1 ? 1 : this.next[this.climb(this.link[cur], i)].get(c));
        this.next[cur].set(c, node);
        this.last = node;
        return true;                                  // a new distinct palindrome appeared
    }

    static build(s) { const t = new Eertree(); for (const c of s) t.add(c); return t; }

    distinct() { return this.len.length - 2; }

    // occurrences of every palindrome: push counts along suffix links, newest node first
    // (a suffix link always points to an older node, so each count is final when pushed)
    occurrences() {
        const occ = this.count.slice();
        for (let v = this.len.length - 1; v >= 2; v--) occ[this.link[v]] += occ[v];
        return occ;
    }

    palindromes() {                                   // recover each node's string by following edges from the roots
        const out = new Array(this.len.length).fill(null);
        out[0] = ''; out[1] = '';
        const stack = [0, 1];
        while (stack.length) {
            const v = stack.pop();
            for (const [c, w] of this.next[v]) { out[w] = v === 0 ? c : c + out[v] + c; stack.push(w); }
        }
        return out;
    }
}
// END core
