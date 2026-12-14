from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def chain(values):
    head = None
    for x in reversed(values):
        head = Node(x, head)
    return head


def binary(a, x):
    """binary-search · Time O(log n), space O(1)."""
    i = bisect_left(a, x)
    return i if i < len(a) and a[i] == x else -1


def insert(a, x):
    """search-insert-position · Time O(log n), space O(1)."""
    return bisect_left(a, x)


def sqrt(x):
    """sqrtx · Time O(log x), space O(1)."""
    l = 0
    r = x + 1
    while r - l > 1:
        mid = (l + r) // 2
        if mid * mid <= x:
            l = mid
        else:
            r = mid
    return l


def first_bad(n, bad):
    """first-bad-version · Time O(log n), space O(1)."""
    l = 1
    r = n
    while l < r:
        mid = (l + r) // 2
        if bad(mid):
            r = mid
        else:
            l = mid + 1
    return l


def bounds(a, x):
    """find-first-and-last-position-of-element-in-sorted-array · Time O(log n), space O(1)."""
    i = binary(a, x)
    return [i, bisect_right(a, x) - 1] if i >= 0 else [-1, -1]


def matrix(a, x):
    """search-a-2d-matrix · Time O(log(nm)), space O(1)."""
    row = bisect_right(a, x, key=lambda row: row[0]) - 1
    return row >= 0 and binary(a[row], x) >= 0


def minimum(a):
    """find-minimum-in-rotated-sorted-array · Time O(log n), space O(1)."""
    l = 0
    r = len(a) - 1
    while l < r:
        mid = (l + r) // 2
        if a[mid] > a[r]:
            l = mid + 1
        else:
            r = mid
    return a[l]


def rotated(a, x):
    """search-in-rotated-sorted-array · Time O(log n), space O(1)."""
    l = 0
    r = len(a) - 1
    while l <= r:
        mid = (l + r) // 2
        if a[mid] == x:
            return mid
        if a[l] <= a[mid]:
            left = a[l] <= x < a[mid]
        else:
            left = not (a[mid] < x <= a[r])
        if left:
            r = mid - 1
        else:
            l = mid + 1
    return -1


def speed(piles, h):
    """koko-eating-bananas · Time O(n log M), space O(1)."""
    return first_bad(max(piles), lambda k: sum((p + k - 1) // k for p in piles) <= h)


def reverse_list(head):
    """reverse-linked-list · Time O(n), space O(1)."""
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev


def middle(head):
    """middle-of-the-linked-list · Time O(n), space O(1)."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def merge_lists(a, b):
    """merge-two-sorted-lists · Time O(n), space O(1)."""
    tail = dummy = Node(0)
    while a and b:
        if a.val > b.val:
            a, b = b, a
        tail.next = a
        tail = a
        a = a.next
    tail.next = a or b
    return dummy.next


def cycle(head):
    """linked-list-cycle · Time O(n), space O(1)."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def list_palindrome(head):
    """palindrome-linked-list · Time O(n), space O(n)."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values == values[::-1]


def remove_last_n(head, n):
    """remove-nth-node-from-end-of-list · Time O(n), space O(1)."""
    slow = fast = dummy = Node(0, head)
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
