def manacher(s: str) -> str:
    _ = "|"
    return palindrome(_ + _.join(s) + _).replace(_, "")


def palindrome(s) -> str:
    n = len(s)
    h = [0] * n
    c = r = best_c = best_r = 0
    for i in range(n):
        if c + r > i:
            h[i] = min(h[c - (i - c)], c + r - i)
        while (
            i - h[i] - 1 >= 0
            and i + h[i] + 1 < n
            and s[i + h[i] + 1] == s[i - h[i] - 1]
        ):
            h[i] += 1
        if i + h[i] > c + r:
            c, r = i, h[i]
        if r > best_r:
            best_c, best_r = c, r
    return s[best_c - best_r : best_c + best_r + 1]
