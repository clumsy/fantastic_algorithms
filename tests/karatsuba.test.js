'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const num = n => { let s = String(1 + R(9)); for (let i = 1; i < n; i++) s += R(10); return s; };
    for (let t = 0; t < 300; t++) {
        const x = R(5) ? num(1 + R(200)) : '0', y = num(1 + R(200)), want = (BigInt(x) * BigInt(y)).toString();
        ok(C.fromDigits(C.karatsuba(C.toDigits(x), C.toDigits(y), null, 1 + R(8))) === want, 'product ' + x + ' * ' + y);
        ok(C.fromDigits(C.schoolbook(C.toDigits(x), C.toDigits(y))) === want, 'schoolbook');
    }
    const x = C.toDigits(num(4096)), y = C.toDigits(num(4096)), s1 = { mults: 0 }, s2 = { mults: 0 };
    C.karatsuba(x, y, s1, 1); C.schoolbook(x, y, s2);
    ok(s1.mults < s2.mults / 10, 'fewer digit products');
    return '4096-digit numbers: ' + s1.mults.toLocaleString() + ' digit products (Karatsuba to single digits) vs ' + s2.mults.toLocaleString() + ' (schoolbook)';
};
