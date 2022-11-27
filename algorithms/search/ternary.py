def ternary(a, f=None, lo=None, hi=None):
    """
    Finds the maximum index in a unimodal list (one peak or dip only).
    Runtime: O(log(n)) worst-case
    Space: O(1) worst-case
    >>> ternary([1,2,3,4,2,1])
    3
    >>> ternary([4,3,2,1,3,4], f=lambda x: -x)
    3
    >>> ternary([1,2,3,4,2,1,4,5,4], lo=5, hi=8)
    7
    """
    lo = lo if lo else 0
    hi = hi if hi else len(a) - 1
    f = f if f else lambda i: i
    while hi - lo > 2:
        m1 = lo + (hi - lo) // 3
        f1 = f(a[m1])
        m2 = hi - (hi - lo) // 3
        f2 = f(a[m2])
        if f1 == f2:
            lo, hi = m1, m2
        elif f1 < f2:
            lo = m1
        else:
            hi = m2
    m = lo + 1
    fl, fm, fr = f(a[lo]), f(a[m]), f(a[hi])
    if fr > max(fm, fl):
        return hi
    if fl > max(fm, fr):
        return lo
    return m
