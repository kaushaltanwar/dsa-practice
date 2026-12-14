import unittest
from itertools import product
import search, structures, graphs, windows, arrays, dynamic


def values(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


class EdgeTests(unittest.TestCase):
    def test_nodes(self):
        head = search.chain([1, 2, 3, 4])
        self.assertEqual(search.middle(head).val, 3)
        self.assertEqual(values(search.reverse_list(head)), [4, 3, 2, 1])
        merged = search.merge_lists(search.chain([1, 3]), search.chain([2, 4]))
        self.assertEqual(values(merged), [1, 2, 3, 4])
        head = search.remove_last_n(merged, 4)
        self.assertEqual(values(head), [2, 3, 4])
        head.next.next.next = head
        self.assertTrue(search.cycle(head))

    def test_tree(self):
        tree = structures.Tree(2, structures.Tree(1), structures.Tree(3))
        self.assertEqual(structures.level_order(structures.invert(tree)), [[2], [3, 1]])

    def test_rotations(self):
        for n in range(1, 15):
            for i in range(n):
                a = list(range(i, n)) + list(range(i))
                for target in range(-1, n + 1):
                    self.assertEqual(
                        search.rotated(a, target),
                        a.index(target) if target in a else -1,
                    )

    def test_small_arrays(self):
        for a in product([-1, 0, 1], repeat=6):
            sums = [sum(a[i:j]) for i in range(6) for j in range(i + 1, 7)]
            self.assertEqual(arrays.subarray_sum(a, 0), sums.count(0))
            self.assertEqual(dynamic.max_sum(a), max(sums))
            self.assertEqual(
                windows.average(a, 2), max(sum(a[i : i + 2]) for i in range(5)) / 2
            )

    def test_grid(self):
        self.assertEqual(graphs.rot([[2, 0, 1]]), -1)
        self.assertEqual(graphs.fill([[1]], 0, 0, 1), [[1]])
