from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


def duplicates(a):
    """contains-duplicate · Time O(n), space O(n)."""
    return len(set(a)) != len(a)


def anagram(a, b):
    """valid-anagram · Time O(n), space O(n)."""
    return Counter(a) == Counter(b)


def two_sum(a, target):
    """two-sum · Time O(n), space O(n)."""
    seen = {}
    for i, x in enumerate(a):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


def intersection(a, b):
    """intersection-of-two-arrays · Time O(n), space O(n)."""
    return set(a) & set(b)


def ransom(note, magazine):
    """ransom-note · Time O(n), space O(n)."""
    return Counter(note) <= Counter(magazine)


def unique(s):
    """first-unique-character-in-a-string · Time O(n), space O(n)."""
    freq = Counter(s)
    return next((i for i, x in enumerate(s) if freq[x] == 1), -1)


def majority(a):
    """majority-element · Time O(n), space O(n)."""
    return Counter(a).most_common(1)[0][0]


def groups(words):
    """group-anagrams · Time O(n log n), space O(n)."""
    groups = defaultdict(list)
    for word in words:
        groups[tuple(sorted(word))].append(word)
    return list(groups.values())


def running(a):
    """running-sum-of-1d-array · Time O(n), space O(n)."""
    return list(accumulate(a))


def pivot(a):
    """find-pivot-index · Time O(n), space O(1)."""
    total = sum(a)
    left = 0
    for i, x in enumerate(a):
        if left == total - left - x:
            return i
        left += x
    return -1


def missing(a):
    """missing-number · Time O(n), space O(1)."""
    return len(a) * (len(a) + 1) // 2 - sum(a)


def move_zeroes(a):
    """move-zeroes · Time O(n), space O(1)."""
    write = 0
    for i, x in enumerate(a):
        if x:
            a[write], a[i] = x, a[write]
            write += 1
    return a


def range_sums(a, queries):
    """range-sum-query-immutable · Time O(n+q), space O(n+q)."""
    prefix = list(accumulate(a, initial=0))
    return [prefix[r + 1] - prefix[l] for l, r in queries]


def products(a):
    """product-of-array-except-self · Time O(n), space O(n)."""
    out = list(accumulate(a, lambda a, b: a * b, initial=1))[:-1]
    suffix = 1
    for i in reversed(range(len(a))):
        out[i] *= suffix
        suffix *= a[i]
    return out


def subarray_sum(a, k):
    """subarray-sum-equals-k · Time O(n), space O(n)."""
    freq = Counter({0: 1})
    total = count = 0
    for x in a:
        total += x
        count += freq[total - k]
        freq[total] += 1
    return count


def balanced_bits(a):
    """contiguous-array · Time O(n), space O(n)."""
    first = {0: -1}
    balance = best = 0
    for i, x in enumerate(a):
        balance += 2 * x - 1
        best = max(best, i - first.setdefault(balance, i))
    return best


def merge(a, m, b, n):
    """merge-sorted-array · Time O(m+n), space O(1)."""
    while n:
        if m and a[m - 1] > b[n - 1]:
            a[m + n - 1] = a[m - 1]
            m -= 1
        else:
            a[m + n - 1] = b[n - 1]
            n -= 1
    return a


def squares(a):
    """squares-of-a-sorted-array · Time O(n), space O(n)."""
    l = 0
    r = len(a) - 1
    out = []
    while l <= r:
        if abs(a[l]) > abs(a[r]):
            out.append(a[l] ** 2)
            l += 1
        else:
            out.append(a[r] ** 2)
            r -= 1
    return out[::-1]


def colors(a):
    """sort-colors · Time O(n), space O(n)."""
    freq = Counter(a)
    a[:] = [x for x in range(3) for _ in range(freq[x])]
    return a


def frequent(a, k):
    """top-k-frequent-elements · Time O(n), space O(n)."""
    buckets = [[] for _ in range(len(a) + 1)]
    for x, count in Counter(a).items():
        buckets[count].append(x)
    return [x for bucket in reversed(buckets) for x in bucket][:k]
