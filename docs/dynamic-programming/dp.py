"""Reference solutions for every recurrence in the post.

Each function returns the answer and, where a figure needs it, the table.
They are checked against the LeetCode example outputs in check().
"""
from functools import lru_cache


def climb(n):                                   # LC 70
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def rob(nums):                                  # LC 198
    dp = [0] * (len(nums) + 1)
    for i, x in enumerate(nums, 1):
        dp[i] = max(dp[i - 1], (dp[i - 2] if i >= 2 else 0) + x)
    return dp[-1], dp


def rob_circle(nums):                           # LC 213: first and last can't both go
    if len(nums) == 1:
        return nums[0]
    return max(rob(nums[1:])[0], rob(nums[:-1])[0])


def target_sum(nums, target):                   # LC 494 -> count subsets summing to P
    total = sum(nums)
    if (total + target) % 2 or abs(target) > total:
        return 0
    p = (total + target) // 2
    dp = [1] + [0] * p
    for x in nums:
        for s in range(p, x - 1, -1):
            dp[s] += dp[s - x]
    return dp[p]


def max_subarray(nums):                         # LC 53, Kadane
    best = cur = nums[0]
    ending = [cur]
    for x in nums[1:]:
        cur = max(x, cur + x)
        ending.append(cur)
        best = max(best, cur)
    return best, ending


def lis(nums):                                  # LC 300, O(n^2)
    dp, prev = [1] * len(nums), [-1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i], prev[i] = dp[j] + 1, j
    return max(dp), dp, prev


def lis_fast(nums):                             # patience sorting, O(n log n)
    import bisect
    tails = []
    for x in nums:
        k = bisect.bisect_left(tails, x)
        tails[k:k + 1] = [x]
    return len(tails)


def unique_paths(m, n):                         # LC 62
    dp = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
    return dp[-1][-1], dp


def min_path_sum(g):                            # LC 64
    m, n = len(g), len(g[0])
    dp = [[0] * n for _ in range(m)]
    for r in range(m):
        for c in range(n):
            up = dp[r - 1][c] if r else float("inf")
            left = dp[r][c - 1] if c else float("inf")
            dp[r][c] = g[r][c] + (0 if r == c == 0 else min(up, left))
    return dp[-1][-1], dp


def lcs(a, b):                                  # LC 1143
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = dp[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1], dp


def edit_distance(a, b):                        # LC 72
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
    # walk back from the corner to recover one optimal script
    path, ops, i, j = [(m, n)], [], m, n
    while i > 0 or j > 0:
        if i and j and a[i - 1] == b[j - 1] and dp[i][j] == dp[i - 1][j - 1]:
            i, j = i - 1, j - 1
        elif i and j and dp[i][j] == dp[i - 1][j - 1] + 1:
            ops.append(f"replace {a[i - 1]} with {b[j - 1]}"); i, j = i - 1, j - 1
        elif i and dp[i][j] == dp[i - 1][j] + 1:
            ops.append(f"delete {a[i - 1]}"); i -= 1
        else:
            ops.append(f"insert {b[j - 1]}"); j -= 1
        path.append((i, j))
    return dp[m][n], dp, path, ops[::-1]


def coin_change(coins, amount):                 # LC 322, unbounded, min
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return (dp[amount] if dp[amount] < INF else -1), dp


def coin_change_ways(coins, amount):            # LC 518, combinations: coins outer
    dp = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]


def combination_sum4(nums, target):             # LC 377, orderings: amount outer
    dp = [1] + [0] * target
    for a in range(1, target + 1):
        for x in nums:
            if x <= a:
                dp[a] += dp[a - x]
    return dp[target]


def can_partition(nums):                        # LC 416, 0/1: capacity downwards
    total = sum(nums)
    if total % 2:
        return False
    half = total // 2
    dp = [True] + [False] * half
    for x in nums:
        for s in range(half, x - 1, -1):
            dp[s] = dp[s] or dp[s - x]
    return dp[half]


def can_partition_wrong(nums):                  # same, but upwards: reuses items
    total = sum(nums)
    half = total // 2
    dp = [True] + [False] * half
    for x in nums:
        for s in range(x, half + 1):
            dp[s] = dp[s] or dp[s - x]
    return dp[half] and total % 2 == 0


def longest_pal_subseq(s):                      # LC 516
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            dp[i][j] = dp[i + 1][j - 1] + 2 if s[i] == s[j] else max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1], dp


def burst_balloons(nums):                       # LC 312, choose the LAST balloon
    a = [1] + nums + [1]
    n = len(a)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for i in range(0, n - length):
            j = i + length
            dp[i][j] = max(dp[i][k] + a[i] * a[k] * a[j] + dp[k][j] for k in range(i + 1, j))
    return dp[0][n - 1]


def stock_cooldown(prices):                     # LC 309, three states
    hold, sold, rest = float("-inf"), float("-inf"), 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)


def stock_k(prices, k):                         # LC 123 (k = 2) and 188
    buy = [float("-inf")] * (k + 1)
    sell = [0] * (k + 1)
    for p in prices:
        for t in range(1, k + 1):
            buy[t] = max(buy[t], sell[t - 1] - p)
            sell[t] = max(sell[t], buy[t] + p)
    return sell[k]


def rob_tree(tree):                             # LC 337; tree as level-order list
    nodes = [None if v is None else [v, None, None] for v in tree]
    kids = iter(nodes[1:])
    for node in nodes:
        if node is None:
            continue
        node[1] = next(kids, None)
        node[2] = next(kids, None)
    pairs = {}

    def go(node):
        if node is None:
            return 0, 0
        lw, lo = go(node[1])
        rw, ro = go(node[2])
        with_ = node[0] + lo + ro                 # take node: children must be skipped
        without = max(lw, lo) + max(rw, ro)       # skip node: children are free
        pairs[id(node)] = (node[0], with_, without)
        return with_, without

    return max(go(nodes[0])), [pairs[id(n)] for n in nodes if n is not None]


def word_break(s, words):                       # LC 139
    ws = set(words)
    dp = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        dp[i] = any(dp[j] and s[j:i] in ws for j in range(i))
    return dp[-1]


def decode_ways(s):                             # LC 91
    dp = [1] + [0] * len(s)
    for i in range(1, len(s) + 1):
        if s[i - 1] != "0":
            dp[i] += dp[i - 1]
        if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
            dp[i] += dp[i - 2]
    return dp[-1]


def shortest_path_all_nodes(graph):             # LC 847, BFS over (node, mask)
    from collections import deque
    n = len(graph)
    full = (1 << n) - 1
    q = deque((v, 1 << v, 0) for v in range(n))
    seen = {(v, 1 << v) for v in range(n)}
    while q:
        v, mask, d = q.popleft()
        if mask == full:
            return d
        for u in graph[v]:
            st = (u, mask | 1 << u)
            if st not in seen:
                seen.add(st)
                q.append((u, st[1], d + 1))


def tsp(dist):                                  # Held-Karp, bitmask DP
    n = len(dist)
    INF = float("inf")
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0
    for mask in range(1 << n):
        for v in range(n):
            if dp[mask][v] == INF:
                continue
            for u in range(n):
                if not mask >> u & 1:
                    nm = mask | 1 << u
                    dp[nm][u] = min(dp[nm][u], dp[mask][v] + dist[v][u])
    return min(dp[(1 << n) - 1][v] + dist[v][0] for v in range(n))


def count_digit_one(n):                         # LC 233, digit DP
    digits = list(map(int, str(n)))

    @lru_cache(None)
    def go(pos, tight, ones):
        if pos == len(digits):
            return ones
        top = digits[pos] if tight else 9
        return sum(go(pos + 1, tight and d == top, ones + (d == 1)) for d in range(top + 1))

    return go(0, True, 0)


def check():
    ok = {
        "70": climb(5) == 8,
        "198": rob([2, 7, 9, 3, 1])[0] == 12,
        "213": rob_circle([2, 3, 2]) == 3 and rob_circle([1, 2, 3, 1]) == 4,
        "494": target_sum([1, 1, 1, 1, 1], 3) == 5 and target_sum([1], 1) == 1,
        "53": max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])[0] == 6,
        "300": lis([10, 9, 2, 5, 3, 7, 101, 18])[0] == 4 and lis_fast([10, 9, 2, 5, 3, 7, 101, 18]) == 4,
        "62": unique_paths(3, 7)[0] == 28,
        "64": min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]])[0] == 7,
        "1143": lcs("abcde", "ace")[0] == 3,
        "72": edit_distance("horse", "ros")[0] == 3 and edit_distance("intention", "execution")[0] == 5,
        "322": coin_change([1, 2, 5], 11)[0] == 3 and coin_change([2], 3)[0] == -1,
        "518": coin_change_ways([1, 2, 5], 5) == 4,
        "377": combination_sum4([1, 2, 3], 4) == 7,
        "416": can_partition([1, 5, 11, 5]) is True and can_partition([1, 2, 3, 5]) is False,
        "416-wrong-order": can_partition_wrong([1, 2, 5]) is True and can_partition([1, 2, 5]) is False,
        "516": longest_pal_subseq("bbbab")[0] == 4,
        "312": burst_balloons([3, 1, 5, 8]) == 167,
        "309": stock_cooldown([1, 2, 3, 0, 2]) == 3,
        "123": stock_k([3, 3, 5, 0, 0, 3, 1, 4], 2) == 6,
        "337": rob_tree([3, 2, 3, None, 3, None, 1])[0] == 7 and rob_tree([3, 4, 5, 1, 3, None, 1])[0] == 9,
        "139": word_break("leetcode", ["leet", "code"]) and not word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]),
        "91": decode_ways("226") == 3 and decode_ways("06") == 0,
        "847": shortest_path_all_nodes([[1, 2, 3], [0], [0], [0]]) == 4,
        "233": count_digit_one(13) == 6,
        "tsp": tsp([[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]]) == 80,
    }
    return ok


if __name__ == "__main__":
    for k, v in check().items():
        print(("PASS " if v else "FAIL ") + k)
