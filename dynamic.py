from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


def stairs(n):
    """climbing-stairs · Time O(n), space O(1)."""
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def cost(a):
    """min-cost-climbing-stairs · Time O(n), space O(1)."""
    prev = cur = 0
    for x in a:
        prev, cur = cur, min(prev, cur) + x
    return min(prev, cur)


def trib(n):
    """n-th-tribonacci-number · Time O(n), space O(1)."""
    a, b, c = 0, 1, 1
    for _ in range(n):
        a, b, c = b, c, a + b + c
    return a


def rob(a):
    """house-robber · Time O(n), space O(1)."""
    prev = cur = 0
    for x in a:
        prev, cur = cur, max(cur, prev + x)
    return cur


def circle(a):
    """house-robber-ii · Time O(n), space O(n)."""
    return a[0] if len(a) == 1 else max(rob(a[1:]), rob(a[:-1]))


def earn(a):
    """delete-and-earn · Time O(n+M), space O(M)."""
    points = [0] * (max(a, default=0) + 1)
    for x in a:
        points[x] += x
    return rob(points)


def max_sum(a):
    """maximum-subarray · Time O(n), space O(1)."""
    best = -inf
    cur = 0
    for x in a:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def lis(a):
    """longest-increasing-subsequence · Time O(n log n), space O(n)."""
    tails = []
    for x in a:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def coins(a, amount):
    """coin-change · Time O(n A), space O(A)."""
    dp = [0] + [inf] * amount
    for coin in a:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    return -1 if dp[-1] == inf else dp[-1]


def cookies(g, s):
    """assign-cookies · Time O(n log n), space O(n)."""
    g.sort()
    i = 0
    for x in sorted(s):
        if i < len(g) and x >= g[i]:
            i += 1
    return i


def jump(a):
    """jump-game · Time O(n), space O(1)."""
    reach = 0
    for i, x in enumerate(a):
        if i > reach:
            return False
        reach = max(reach, i + x)
    return True


def flowers(a, n):
    """can-place-flowers · Time O(n), space O(1)."""
    for i, x in enumerate(a):
        if not x and (i == 0 or not a[i - 1]) and (i + 1 == len(a) or not a[i + 1]):
            a[i] = 1
            n -= 1
    return n <= 0


def merge_intervals(a):
    """merge-intervals · Time O(n log n), space O(n)."""
    out = []
    for l, r in sorted(a):
        if out and l <= out[-1][1]:
            out[-1][1] = max(out[-1][1], r)
        else:
            out.append([l, r])
    return out


def erase(a):
    """non-overlapping-intervals · Time O(n log n), space O(n)."""
    end = -inf
    removed = 0
    for l, r in sorted(a, key=lambda x: x[1]):
        if l < end:
            removed += 1
        else:
            end = r
    return removed


def partition(s):
    """partition-labels · Time O(n), space O(n)."""
    last = {x: i for i, x in enumerate(s)}
    start = end = 0
    out = []
    for i, x in enumerate(s):
        end = max(end, last[x])
        if i == end:
            out.append(i - start + 1)
            start = i + 1
    return out
