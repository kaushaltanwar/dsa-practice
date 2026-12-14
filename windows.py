from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


def reverse(a):
    """reverse-string · Time O(n), space O(1)."""
    a.reverse()
    return a


def palindrome(s):
    """valid-palindrome · Time O(n), space O(n)."""
    s = "".join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]


def sorted_pair(a, target):
    """two-sum-ii-input-array-is-sorted · Time O(n), space O(1)."""
    l = 0
    r = len(a) - 1
    while l < r:
        total = a[l] + a[r]
        if total == target:
            return [l + 1, r + 1]
        if total < target:
            l += 1
        else:
            r -= 1


def deduplicate(a):
    """remove-duplicates-from-sorted-array · Time O(n), space O(1)."""
    size = 0
    for x in a:
        if not size or x != a[size - 1]:
            a[size] = x
            size += 1
    return size


def water(a):
    """container-with-most-water · Time O(n), space O(1)."""
    l = best = 0
    r = len(a) - 1
    while l < r:
        best = max(best, (r - l) * min(a[l], a[r]))
        if a[l] < a[r]:
            l += 1
        else:
            r -= 1
    return best


def triples(a):
    """3sum · Time O(n²), space O(n²)."""
    a.sort()
    out = set()
    for i, x in enumerate(a):
        l = i + 1
        r = len(a) - 1
        while l < r:
            total = x + a[l] + a[r]
            if total == 0:
                out.add((x, a[l], a[r]))
            if total < 0:
                l += 1
            else:
                r -= 1
    return out


def average(a, k):
    """maximum-average-subarray-i · Time O(n), space O(k)."""
    best = total = sum(a[:k])
    for i in range(k, len(a)):
        total += a[i] - a[i - k]
        best = max(best, total)
    return best / k


def vowels(s, k):
    """maximum-number-of-vowels-in-a-substring-of-given-length · Time O(n), space O(n)."""
    return round(average([int(c in "aeiou") for c in s], k) * k)


def permutation(s, t):
    """permutation-in-string · Time O(n), space O(1)."""
    need = Counter(s)
    window = Counter()
    for i, c in enumerate(t):
        window[c] += 1
        if i >= len(s):
            window[t[i - len(s)]] -= 1
        if window == need:
            return True
    return False


def profit(a):
    """best-time-to-buy-and-sell-stock · Time O(n), space O(1)."""
    low = inf
    best = 0
    for x in a:
        low = min(low, x)
        best = max(best, x - low)
    return best


def shortest(target, a):
    """minimum-size-subarray-sum · Time O(n), space O(1)."""
    l = total = 0
    best = inf
    for r, x in enumerate(a):
        total += x
        while total >= target:
            best = min(best, r - l + 1)
            total -= a[l]
            l += 1
    return 0 if best == inf else best


def distinct(s):
    """longest-substring-without-repeating-characters · Time O(n), space O(n)."""
    last = {}
    l = best = 0
    for i, c in enumerate(s):
        l = max(l, last.get(c, -1) + 1)
        last[c] = i
        best = max(best, i - l + 1)
    return best


def fruit(a):
    """fruit-into-baskets · Time O(n), space O(1)."""
    freq = Counter()
    l = best = 0
    for i, x in enumerate(a):
        freq[x] += 1
        while len(freq) > 2:
            freq[a[l]] -= 1
            if not freq[a[l]]:
                del freq[a[l]]
            l += 1
        best = max(best, i - l + 1)
    return best


def ones(a, k):
    """max-consecutive-ones-iii · Time O(n), space O(1)."""
    l = best = 0
    for i, x in enumerate(a):
        k -= 1 - x
        while k < 0:
            k += 1 - a[l]
            l += 1
        best = max(best, i - l + 1)
    return best


def replacement(s, k):
    """longest-repeating-character-replacement · Time O(n), space O(1)."""
    freq = Counter()
    l = best = 0
    for i, c in enumerate(s):
        freq[c] += 1
        while i - l + 1 - max(freq.values()) > k:
            freq[s[l]] -= 1
            l += 1
        best = max(best, i - l + 1)
    return best
