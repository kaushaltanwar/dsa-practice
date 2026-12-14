from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


class Tree:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def levels(root):
    queue = deque([root] if root else [])
    while queue:
        row = []
        for _ in range(len(queue)):
            node = queue.popleft()
            row.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        yield row


def valid(s):
    """valid-parentheses · Time O(n), space O(n)."""
    pairs = dict(zip("([{", ")]}"))
    stack = []
    for c in s:
        if c in pairs:
            stack.append(pairs[c])
        elif not stack or stack.pop() != c:
            return False
    return not stack


def baseball(ops):
    """baseball-game · Time O(n), space O(n)."""
    scores = []
    for op in ops:
        if op == "C":
            scores.pop()
        elif op == "D":
            scores.append(2 * scores[-1])
        elif op == "+":
            scores.append(sum(scores[-2:]))
        else:
            scores.append(int(op))
    return sum(scores)


def backspace(a, b):
    """backspace-string-compare · Time O(n), space O(n)."""

    def clean(s):
        out = []
        for c in s:
            if c != "#":
                out.append(c)
            elif out:
                out.pop()
        return out

    return clean(a) == clean(b)


def min_stack(ops):
    """min-stack · Time O(n), space O(n)."""
    stack = []
    out = []
    for op, *args in ops:
        if op == "push":
            stack.append((args[0], min(args[0], stack[-1][1] if stack else inf)))
        elif op == "pop":
            stack.pop()
        else:
            out.append(stack[-1][op == "getMin"])
    return out


def greater(query, a):
    """next-greater-element-i · Time O(n), space O(n)."""
    stack = []
    next_value = {}
    for x in a:
        while stack and x > stack[-1]:
            next_value[stack.pop()] = x
        stack.append(x)
    return [next_value.get(x, -1) for x in query]


def temperatures(a):
    """daily-temperatures · Time O(n), space O(n)."""
    stack = []
    out = [0] * len(a)
    for i, x in enumerate(a):
        while stack and a[stack[-1]] < x:
            j = stack.pop()
            out[j] = i - j
        stack.append(i)
    return out


def rpn(tokens):
    """evaluate-reverse-polish-notation · Time O(n), space O(n)."""
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            stack.append(
                {
                    "+": lambda: a + b,
                    "-": lambda: a - b,
                    "*": lambda: a * b,
                    "/": lambda: int(a / b),
                }[t]()
            )
        else:
            stack.append(int(t))
    return stack[0]


def simplify(path):
    """simplify-path · Time O(n), space O(n)."""
    stack = []
    for p in path.split("/"):
        if p == "..":
            if stack:
                stack.pop()
        elif p not in ("", "."):
            stack.append(p)
    return "/" + "/".join(stack)


def queue_ops(ops):
    """implement-queue-using-stacks · Time O(n), space O(n)."""
    front = []
    back = []
    out = []
    for op, *args in ops:
        if op == "push":
            back.append(args[0])
        elif op == "empty":
            out.append(not (front or back))
        else:
            if not front:
                while back:
                    front.append(back.pop())
            out.append(front.pop() if op == "pop" else front[-1])
    return out


def stack_ops(ops):
    """implement-stack-using-queues · Time O(n²), space O(n)."""
    q = deque()
    out = []
    for op, *args in ops:
        if op == "push":
            q.append(args[0])
            for _ in range(len(q) - 1):
                q.append(q.popleft())
        elif op == "empty":
            out.append(not q)
        else:
            out.append(q.popleft() if op == "pop" else q[0])
    return out


def recent(times):
    """number-of-recent-calls · Time O(n), space O(n)."""
    q = deque()
    out = []
    for t in times:
        q.append(t)
        while q[0] < t - 3000:
            q.popleft()
        out.append(len(q))
    return out


def tickets(a, k):
    """time-needed-to-buy-tickets · Time O(n), space O(1)."""
    return sum(min(x, a[k] - (i > k)) for i, x in enumerate(a))


def depth(t):
    """maximum-depth-of-binary-tree · Time O(n), space O(h)."""
    return 1 + max(depth(t.left), depth(t.right)) if t else 0


def same(a, b):
    """same-tree · Time O(n), space O(h)."""
    if not a or not b:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)


def invert(t):
    """invert-binary-tree · Time O(n), space O(h)."""
    if t:
        t.left, t.right = invert(t.right), invert(t.left)
    return t


def balanced(t):
    """balanced-binary-tree · Time O(n), space O(h)."""

    def height(node):
        if not node:
            return 0
        l = height(node.left)
        r = height(node.right)
        return -1 if min(l, r) < 0 or abs(l - r) > 1 else max(l, r) + 1

    return height(t) >= 0


def level_order(t):
    """binary-tree-level-order-traversal · Time O(n), space O(n)."""
    return list(levels(t))


def right_view(t):
    """binary-tree-right-side-view · Time O(n), space O(n)."""
    return [row[-1] for row in levels(t)]


def bst(t, low=-inf, high=inf):
    """validate-binary-search-tree · Time O(n), space O(h)."""
    return (
        not t
        or low < t.val < high
        and bst(t.left, low, t.val)
        and bst(t.right, t.val, high)
    )


def kth(t, k):
    """kth-smallest-element-in-a-bst · Time O(h+k), space O(h)."""
    stack = []
    while t or stack:
        while t:
            stack.append(t)
            t = t.left
        t = stack.pop()
        k -= 1
        if k == 0:
            return t.val
        t = t.right
