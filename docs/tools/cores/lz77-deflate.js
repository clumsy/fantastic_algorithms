// BEGIN core
// LZ77 and DEFLATE (RFC 1951), the format inside zip, gzip and PNG. LZ77 replaces a repeated stretch of bytes by
// a back-reference (length, distance) to an earlier copy within the last 32 KiB; DEFLATE then Huffman-codes the
// literals and lengths with one code and the distances with another, and sends the two codes as code lengths.
// The matcher uses hash chains on 3-byte prefixes with one step of lazy matching, like zlib's default levels.
// ---- LZ77
function lz77(data, { maxChain = 128, lazy = true, window = 32768 } = {}) {
    const n = data.length, HB = 15, head = new Int32Array(1 << HB).fill(-1), prev = new Int32Array(n).fill(-1), out = [];
    const hash = i => ((data[i] << 10) ^ (data[i + 1] << 5) ^ data[i + 2]) & ((1 << HB) - 1);
    const insert = i => { if (i + 2 < n) { const h = hash(i); prev[i] = head[h]; head[h] = i; } };
    const longest = i => {                       // the longest earlier match at i, among the last maxChain candidates
        let best = 0, dist = 0;
        if (i + 2 >= n) return [0, 0];
        for (let j = head[hash(i)], c = 0; j >= 0 && i - j <= window && c < maxChain; j = prev[j], c++) {
            let k = 0; const lim = Math.min(258, n - i);
            while (k < lim && data[j + k] === data[i + k]) k++;
            if (k > best) { best = k; dist = i - j; if (k === lim) break; }
        }
        return best >= 3 ? [best, dist] : [0, 0];
    };
    let i = 0;
    while (i < n) {
        const [len, dist] = longest(i);
        if (!len) { insert(i); out.push(data[i]); i++; continue; }
        insert(i);
        if (lazy && len < 32 && i + 1 < n && longest(i + 1)[0] > len) { out.push(data[i]); i++; continue; }   // a longer match one byte later wins
        out.push([len, dist]);
        for (let k = 1; k < len; k++) insert(i + k);
        i += len;
    }
    return out;                                   // numbers are literals, [length, distance] pairs are copies
}
function lz77Expand(tokens) {
    const out = [];
    for (const t of tokens) {
        if (typeof t === 'number') out.push(t);
        else { const [len, dist] = t, start = out.length - dist; for (let k = 0; k < len; k++) out.push(out[start + k]); }
    }
    return out;
}
// ---- DEFLATE tables: lengths 3..258 and distances 1..32768 as a base symbol plus extra bits
const LEN_BASE = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258];
const LEN_EXTRA = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0];
const DIST_BASE = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145, 8193, 12289, 16385, 24577];
const DIST_EXTRA = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13];
const CL_ORDER = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15];
function symbolOf(base, v) { let s = base.length - 1; while (base[s] > v) s--; return s; }
// optimal prefix code lengths no longer than maxLen, by package-merge (Larmore and Hirschberg, 1990)
function limitedLengths(freqs, maxLen) {
    const used = freqs.map((f, i) => [f, i]).filter(x => x[0] > 0), lens = new Array(freqs.length).fill(0);
    if (used.length === 1) { lens[used[0][1]] = 1; return lens; }
    if (!used.length) return lens;
    const leaves = used.sort((a, b) => a[0] - b[0]).map(([w, i]) => ({ w, items: [i] }));
    let list = leaves.slice();
    for (let level = 1; level < maxLen; level++) {
        const pk = []; for (let k = 0; k + 1 < list.length; k += 2) pk.push({ w: list[k].w + list[k + 1].w, items: list[k].items.concat(list[k + 1].items) });
        list = leaves.concat(pk).sort((a, b) => a.w - b.w);
    }
    for (const node of list.slice(0, 2 * leaves.length - 2)) for (const i of node.items) lens[i]++;
    return lens;
}
function canonicalCodes(lens) {                   // RFC 1951 section 3.2.2
    const maxL = Math.max(0, ...lens), count = new Array(maxL + 1).fill(0), next = new Array(maxL + 2).fill(0), codes = new Array(lens.length).fill(0);
    lens.forEach(l => { if (l) count[l]++; });
    let code = 0; for (let b = 1; b <= maxL; b++) { code = (code + count[b - 1]) << 1; next[b] = code; }
    lens.forEach((l, i) => { if (l) codes[i] = next[l]++; });
    return codes;
}
// ---- bit I/O, least significant bit first; Huffman codes go most significant bit first, so they are reversed
function bitWriter() {
    const bytes = []; let acc = 0, nb = 0;
    return {
        bits(v, n) { for (let k = 0; k < n; k++) { acc |= ((v >>> k) & 1) << nb; if (++nb === 8) { bytes.push(acc); acc = 0; nb = 0; } } },
        code(c, len) { for (let k = len - 1; k >= 0; k--) { acc |= ((c >>> k) & 1) << nb; if (++nb === 8) { bytes.push(acc); acc = 0; nb = 0; } } },
        done() { if (nb) bytes.push(acc); return bytes; },
    };
}
// ---- the compressor: one dynamic-Huffman block for the whole input (or a stored block if that is smaller)
function deflate(data, opts) {
    const tokens = lz77(data, opts), lf = new Array(286).fill(0), df = new Array(30).fill(0);
    for (const t of tokens) { if (typeof t === 'number') lf[t]++; else { lf[257 + symbolOf(LEN_BASE, t[0])]++; df[symbolOf(DIST_BASE, t[1])]++; } }
    lf[256] = 1;
    if (!df.some(x => x)) df[0] = 1;
    const ll = limitedLengths(lf, 15), dl = limitedLengths(df, 15);
    let nl = 286; while (nl > 257 && !ll[nl - 1]) nl--;
    let nd = 30; while (nd > 1 && !dl[nd - 1]) nd--;
    const seq = ll.slice(0, nl).concat(dl.slice(0, nd)), rle = [];      // code lengths, run-length coded with 16, 17, 18
    for (let i = 0; i < seq.length;) {
        let r = 1; while (i + r < seq.length && seq[i + r] === seq[i]) r++;
        if (seq[i] === 0 && r >= 3) { const k = Math.min(r, 138); rle.push(k >= 11 ? [18, k - 11, 7] : [17, k - 3, 3]); i += k; }
        else if (seq[i] !== 0 && r >= 4) { rle.push([seq[i]]); const k = Math.min(r - 1, 6); rle.push([16, k - 3, 2]); i += 1 + k; }
        else { rle.push([seq[i]]); i++; }
    }
    const cf = new Array(19).fill(0); rle.forEach(x => cf[x[0]]++);
    const cl = limitedLengths(cf, 7), cc = canonicalCodes(cl);
    let ncl = 19; while (ncl > 4 && !cl[CL_ORDER[ncl - 1]]) ncl--;
    const lc = canonicalCodes(ll), dc = canonicalCodes(dl), w = bitWriter();
    w.bits(1, 1); w.bits(2, 2); w.bits(nl - 257, 5); w.bits(nd - 1, 5); w.bits(ncl - 4, 4);
    for (let k = 0; k < ncl; k++) w.bits(cl[CL_ORDER[k]], 3);
    for (const [s, extra, nbits] of rle) { w.code(cc[s], cl[s]); if (nbits) w.bits(extra, nbits); }
    for (const t of tokens) {
        if (typeof t === 'number') { w.code(lc[t], ll[t]); continue; }
        const ls = symbolOf(LEN_BASE, t[0]), ds = symbolOf(DIST_BASE, t[1]);
        w.code(lc[257 + ls], ll[257 + ls]); w.bits(t[0] - LEN_BASE[ls], LEN_EXTRA[ls]);
        w.code(dc[ds], dl[ds]); w.bits(t[1] - DIST_BASE[ds], DIST_EXTRA[ds]);
    }
    w.code(lc[256], ll[256]);
    const out = w.done();
    if (out.length <= data.length + 5 * Math.max(1, Math.ceil(data.length / 65535))) return { bytes: out, tokens, stored: false };
    const st = [];                                // incompressible: stored blocks of at most 65,535 bytes
    let p = 0;
    do {                                          // at least one block, even for empty input
        const chunk = data.slice(p, p + 65535), last = p + 65535 >= data.length ? 1 : 0, L = chunk.length;
        st.push(last, L & 255, L >> 8, ~L & 255, (~L >> 8) & 255, ...chunk);
        p += 65535;
    } while (p < data.length);
    return { bytes: st, tokens, stored: true };
}
// ---- the decompressor: stored, fixed and dynamic blocks, so it also reads what zlib writes
function inflate(bytes) {
    let pos = 0, bit = 0;
    const need = () => { if (pos >= bytes.length) throw new Error('unexpected end of data'); };
    const bits = n => { let v = 0; for (let k = 0; k < n; k++) { need(); v |= ((bytes[pos] >> bit) & 1) << k; if (++bit === 8) { bit = 0; pos++; } } return v; };
    const decoder = lens => {                     // canonical decoding: walk the code one bit at a time
        const maxL = Math.max(0, ...lens), count = new Array(maxL + 1).fill(0), sym = [];
        lens.forEach(l => { if (l) count[l]++; });
        for (let l = 1; l <= maxL; l++) lens.forEach((x, i) => { if (x === l) sym.push(i); });
        return () => {
            let code = 0, first = 0, index = 0;
            for (let l = 1; l <= maxL; l++) {
                need(); code |= (bytes[pos] >> bit) & 1; if (++bit === 8) { bit = 0; pos++; }
                const c = count[l]; if (code - first < c) return sym[index + code - first];
                index += c; first = (first + c) << 1; code <<= 1;
            }
            throw new Error('bad Huffman code');
        };
    };
    const out = [];
    let last = 0;
    while (!last) {
        last = bits(1); const type = bits(2);
        if (type === 0) {
            if (bit) { bit = 0; pos++; }
            const len = bytes[pos] | bytes[pos + 1] << 8; pos += 4;
            for (let k = 0; k < len; k++) out.push(bytes[pos++]);
            continue;
        }
        let lit, dst;
        if (type === 1) {
            const l = []; for (let i = 0; i < 288; i++) l.push(i < 144 ? 8 : i < 256 ? 9 : i < 280 ? 7 : 8);
            lit = decoder(l); dst = decoder(new Array(30).fill(5));
        } else if (type === 2) {
            const nl = bits(5) + 257, nd = bits(5) + 1, ncl = bits(4) + 4, cl = new Array(19).fill(0);
            for (let k = 0; k < ncl; k++) cl[CL_ORDER[k]] = bits(3);
            const cdec = decoder(cl), seq = [];
            while (seq.length < nl + nd) {
                const s = cdec();
                if (s < 16) seq.push(s);
                else if (s === 16) { const r = 3 + bits(2), v = seq[seq.length - 1]; for (let k = 0; k < r; k++) seq.push(v); }
                else { const r = s === 17 ? 3 + bits(3) : 11 + bits(7); for (let k = 0; k < r; k++) seq.push(0); }
            }
            lit = decoder(seq.slice(0, nl)); dst = decoder(seq.slice(nl));
        } else throw new Error('bad block type');
        for (;;) {
            const s = lit();
            if (s < 256) out.push(s);
            else if (s === 256) break;
            else {
                const li = s - 257, len = LEN_BASE[li] + bits(LEN_EXTRA[li]), di = dst(), dist = DIST_BASE[di] + bits(DIST_EXTRA[di]);
                const start = out.length - dist; for (let k = 0; k < len; k++) out.push(out[start + k]);
            }
        }
    }
    return out;
}
function bytesOf(str) { return Array.from(new TextEncoder().encode(str)); }
// END core
