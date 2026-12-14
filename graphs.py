from collections import Counter, defaultdict, deque
from itertools import accumulate, combinations, permutations
from bisect import bisect_left, bisect_right
from math import isqrt, inf


def reachable(adj, start):
    seen = {start}
    stack = [start]
    while stack:
        for v in adj[stack.pop()]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def cells(grid):
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            yield i, j, value


def neighbors(g, i, j):
    for r, c in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= r < len(g) and 0 <= c < len(g[0]):
            yield r, c


def paint(g, i, j, color):
    old = g[i][j]
    if old == color:
        return 0
    g[i][j] = color
    stack = [(i, j)]
    size = 0
    while stack:
        size += 1
        for r, c in neighbors(g, *stack.pop()):
            if g[r][c] == old:
                g[r][c] = color
                stack.append((r, c))
    return size


def path(n, edges, start, end):
    """find-if-path-exists-in-graph · Time O(V+E), space O(V+E)."""
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return end in reachable(adj, start)


def judge(n, trust):
    """find-the-town-judge · Time O(V+E), space O(V)."""
    score = [0] * (n + 1)
    for a, b in trust:
        score[a] -= 1
        score[b] += 1
    return next((i for i in range(1, n + 1) if score[i] == n - 1), -1)


def rooms(keys):
    """keys-and-rooms · Time O(V+E), space O(V)."""
    return len(reachable(keys, 0)) == len(keys)


def fill(g, r, c, color):
    """flood-fill · Time O(nm), space O(nm)."""
    paint(g, r, c, color)
    return g


def islands(g):
    """number-of-islands · Time O(nm), space O(nm)."""
    return sum(1 for i, j, x in cells(g) if x == "1" and paint(g, i, j, "0"))


def area(g):
    """max-area-of-island · Time O(nm), space O(nm)."""
    return max((paint(g, i, j, 0) for i, j, x in cells(g) if x), default=0)


def rot(g):
    """rotting-oranges · Time O(nm), space O(nm)."""
    q = deque((i, j, 0) for i, j, x in cells(g) if x == 2)
    time = 0
    while q:
        i, j, time = q.popleft()
        for r, c in neighbors(g, i, j):
            if g[r][c] == 1:
                g[r][c] = 2
                q.append((r, c, time + 1))
    return -1 if any(1 in row for row in g) else time


def distances(g):
    """01-matrix · Time O(nm), space O(nm)."""
    q = deque()
    for i, j, x in cells(g):
        if x:
            g[i][j] = inf
        else:
            q.append((i, j))
    while q:
        i, j = q.popleft()
        for r, c in neighbors(g, i, j):
            if g[r][c] == inf:
                g[r][c] = g[i][j] + 1
                q.append((r, c))
    return g


def courses(n, prerequisites):
    """course-schedule · Time O(V+E), space O(V+E)."""
    adj = [[] for _ in range(n)]
    degree = [0] * n
    for a, b in prerequisites:
        adj[b].append(a)
        degree[a] += 1
    q = deque(i for i in range(n) if degree[i] == 0)
    while q:
        for v in adj[q.popleft()]:
            degree[v] -= 1
            if not degree[v]:
                q.append(v)
    return not any(degree)


def subsets(a):
    """subsets · Time O(n 2ⁿ), space O(n 2ⁿ)."""
    out = [[]]
    for x in a:
        out += [s + [x] for s in out]
    return out


def choose(n, k):
    """combinations · Time O(n+k C(n,k)), space O(n+k C(n,k))."""
    return list(map(list, combinations(range(1, n + 1), k)))


def permute(a):
    """permutations · Time O(n n!), space O(n n!)."""
    return list(map(list, permutations(a)))


def letters(digits):
    """letter-combinations-of-a-phone-number · Time O(n 4ⁿ), space O(n 4ⁿ)."""
    groups = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    out = [""] if digits else []
    for d in digits:
        out = [s + c for s in out for c in groups[int(d) - 2]]
    return out


def sums(a, target):
    """combination-sum · Time O((n+1)^(target+1)), space O((n+1)^(target+1))."""
    out = []
    path = []

    def visit(start, left):
        if left == 0:
            out.append(path.copy())
            return
        for i in range(start, len(a)):
            if a[i] <= left:
                path.append(a[i])
                visit(i, left - a[i])
                path.pop()

    visit(0, target)
    return out


def parentheses(n):
    """generate-parentheses · Time O(n 4ⁿ), space O(n 4ⁿ)."""
    out = []

    def visit(s, left, right):
        if right == n:
            out.append(s)
            return
        if left < n:
            visit(s + "(", left + 1, right)
        if right < left:
            visit(s + ")", left, right + 1)

    visit("", 0, 0)
    return out
