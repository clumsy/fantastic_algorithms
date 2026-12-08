// BEGIN core
// ChaCha20 (Bernstein, 2008; RFC 8439): a stream cipher. Its state is 16 32-bit words: 4 constants, 8 of key, a
// 32-bit block counter and 3 words of nonce. Twenty rounds of quarter rounds, each only additions, XORs and
// rotations (ARX), alternate between the columns and the diagonals of the 4 x 4 state; adding the input state
// to the result makes it one-way. Each 64-byte block of keystream is XORed with the plaintext. A (key, nonce)
// pair must never be reused. For learning: real use needs a MAC on the ciphertext (ChaCha20-Poly1305).
const rotl = (x, n) => (x << n) | (x >>> (32 - n));
function quarterRound(s, a, b, c, d) {
    s[a] = (s[a] + s[b]) >>> 0; s[d] = rotl(s[d] ^ s[a], 16) >>> 0;
    s[c] = (s[c] + s[d]) >>> 0; s[b] = rotl(s[b] ^ s[c], 12) >>> 0;
    s[a] = (s[a] + s[b]) >>> 0; s[d] = rotl(s[d] ^ s[a], 8) >>> 0;
    s[c] = (s[c] + s[d]) >>> 0; s[b] = rotl(s[b] ^ s[c], 7) >>> 0;
}
const le32 = (b, o) => (b[o] | b[o + 1] << 8 | b[o + 2] << 16 | b[o + 3] << 24) >>> 0;
function chachaState(key, counter, nonce) {
    const s = new Uint32Array(16);
    s[0] = 0x61707865; s[1] = 0x3320646e; s[2] = 0x79622d32; s[3] = 0x6b206574;   // "expand 32-byte k"
    for (let i = 0; i < 8; i++) s[4 + i] = le32(key, 4 * i);
    s[12] = counter >>> 0;
    for (let i = 0; i < 3; i++) s[13 + i] = le32(nonce, 4 * i);
    return s;
}
function chachaBlock(key, counter, nonce, rounds = 20) {   // 64 bytes of keystream
    const init = chachaState(key, counter, nonce), x = Uint32Array.from(init);
    for (let r = 0; r < rounds; r++) {
        if (r % 2 === 0) { quarterRound(x, 0, 4, 8, 12); quarterRound(x, 1, 5, 9, 13); quarterRound(x, 2, 6, 10, 14); quarterRound(x, 3, 7, 11, 15); }   // columns
        else { quarterRound(x, 0, 5, 10, 15); quarterRound(x, 1, 6, 11, 12); quarterRound(x, 2, 7, 8, 13); quarterRound(x, 3, 4, 9, 14); }           // diagonals
    }
    const out = new Uint8Array(64);
    for (let i = 0; i < 16; i++) { const w = (x[i] + init[i]) >>> 0; out[4 * i] = w & 255; out[4 * i + 1] = w >>> 8 & 255; out[4 * i + 2] = w >>> 16 & 255; out[4 * i + 3] = w >>> 24; }
    return out;
}
function chacha20(key, nonce, counter, data) {     // encryption and decryption are the same XOR
    const out = new Uint8Array(data.length);
    for (let o = 0, c = counter; o < data.length; o += 64, c++) {
        const ks = chachaBlock(key, c, nonce);
        for (let i = 0; i < 64 && o + i < data.length; i++) out[o + i] = data[o + i] ^ ks[i];
    }
    return out;
}
// how quickly the rounds diffuse: flip one bit of the input (in the nonce) and count how many keystream bits change
function diffusion(key, nonce, rounds) {
    const n2 = Uint8Array.from(nonce); n2[0] ^= 1;
    const a = chachaBlock(key, 0, nonce, rounds), b = chachaBlock(key, 0, n2, rounds);
    let d = 0; for (let i = 0; i < 64; i++) { let v = a[i] ^ b[i]; while (v) { d += v & 1; v >>= 1; } }
    return d;
}
const utf8 = s => new TextEncoder().encode(s);
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
// END core
