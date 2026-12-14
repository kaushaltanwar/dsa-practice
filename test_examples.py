import unittest
import arrays
import windows
import search
import structures
import graphs
import dynamic


class Examples(unittest.TestCase):
    def test_001_duplicates(self):
        self.assertEqual(arrays.duplicates([1, 1]), True)

    def test_002_anagram(self):
        self.assertEqual(arrays.anagram("tea", "eat"), True)

    def test_003_two_sum(self):
        self.assertEqual(arrays.two_sum([3, 3], 6), [0, 1])

    def test_004_intersection(self):
        self.assertEqual(arrays.intersection([1, 2], [2]), {2})

    def test_005_ransom(self):
        self.assertEqual(arrays.ransom("aa", "abc"), False)

    def test_006_unique(self):
        self.assertEqual(arrays.unique("aab"), 2)

    def test_007_majority(self):
        self.assertEqual(arrays.majority([1, 2, 2]), 2)

    def test_008_groups(self):
        self.assertEqual(arrays.groups(["tea", "eat"]), [["tea", "eat"]])

    def test_009_running(self):
        self.assertEqual(arrays.running([1, 2]), [1, 3])

    def test_010_pivot(self):
        self.assertEqual(arrays.pivot([1, 3, 1]), 1)

    def test_011_missing(self):
        self.assertEqual(arrays.missing([0, 2]), 1)

    def test_012_move_zeroes(self):
        self.assertEqual(arrays.move_zeroes([0, 2, 0, 1]), [2, 1, 0, 0])

    def test_013_range_sums(self):
        self.assertEqual(arrays.range_sums([2, 4, 5], [(1, 2)]), [9])

    def test_014_products(self):
        self.assertEqual(arrays.products([1, 0, 3]), [0, 3, 0])

    def test_015_subarray_sum(self):
        self.assertEqual(arrays.subarray_sum([1, -1, 1], 1), 3)

    def test_016_balanced_bits(self):
        self.assertEqual(arrays.balanced_bits([0, 1, 1]), 2)

    def test_017_merge(self):
        self.assertEqual(arrays.merge([1, 3, 0], 2, [2], 1), [1, 2, 3])

    def test_018_squares(self):
        self.assertEqual(arrays.squares([-2, 1]), [1, 4])

    def test_019_colors(self):
        self.assertEqual(arrays.colors([2, 0, 1]), [0, 1, 2])

    def test_020_frequent(self):
        self.assertEqual(arrays.frequent([1, 2, 1], 1), [1])

    def test_021_reverse(self):
        self.assertEqual(windows.reverse(["a", "b"]), ["b", "a"])

    def test_022_palindrome(self):
        self.assertEqual(windows.palindrome("A, a"), True)

    def test_023_sorted_pair(self):
        self.assertEqual(windows.sorted_pair([2, 5], 7), [1, 2])

    def test_024_deduplicate(self):
        self.assertEqual(windows.deduplicate([1, 1, 2]), 2)

    def test_025_water(self):
        self.assertEqual(windows.water([3, 1, 2]), 4)

    def test_026_triples(self):
        self.assertEqual(windows.triples([-1, 0, 1]), {(-1, 0, 1)})

    def test_027_average(self):
        self.assertEqual(windows.average([1, 4, 2], 2), 3)

    def test_028_vowels(self):
        self.assertEqual(windows.vowels("bace", 3), 2)

    def test_029_permutation(self):
        self.assertEqual(windows.permutation("ab", "cba"), True)

    def test_030_profit(self):
        self.assertEqual(windows.profit([7, 1, 5]), 4)

    def test_031_shortest(self):
        self.assertEqual(windows.shortest(7, [2, 3, 4]), 2)

    def test_032_distinct(self):
        self.assertEqual(windows.distinct("abba"), 2)

    def test_033_fruit(self):
        self.assertEqual(windows.fruit([1, 2, 1, 3]), 3)

    def test_034_ones(self):
        self.assertEqual(windows.ones([1, 0, 1], 1), 3)

    def test_035_replacement(self):
        self.assertEqual(windows.replacement("AABA", 1), 4)

    def test_036_binary(self):
        self.assertEqual(search.binary([1, 3], 2), -1)

    def test_037_insert(self):
        self.assertEqual(search.insert([1, 3], 2), 1)

    def test_038_sqrt(self):
        self.assertEqual(search.sqrt(17), 4)

    def test_039_first_bad(self):
        self.assertEqual(search.first_bad(8, lambda i: i >= 5), 5)

    def test_040_bounds(self):
        self.assertEqual(search.bounds([1, 2, 2], 2), [1, 2])

    def test_041_matrix(self):
        self.assertEqual(search.matrix([[1, 2], [4, 5]], 4), True)

    def test_042_minimum(self):
        self.assertEqual(search.minimum([3, 4, 1, 2]), 1)

    def test_043_rotated(self):
        self.assertEqual(search.rotated([4, 5, 1, 2], 2), 3)

    def test_044_speed(self):
        self.assertEqual(search.speed([3, 6, 7, 11], 8), 4)

    def test_045_reverse_list(self):
        self.assertEqual(search.reverse_list(None), None)

    def test_046_middle(self):
        self.assertEqual(search.middle(None), None)

    def test_047_merge_lists(self):
        self.assertEqual(search.merge_lists(None, None), None)

    def test_048_cycle(self):
        self.assertEqual(search.cycle(search.chain([1, 2])), False)

    def test_049_list_palindrome(self):
        self.assertEqual(search.list_palindrome(search.chain([1, 2, 1])), True)

    def test_050_remove_last_n(self):
        self.assertEqual(search.remove_last_n(search.chain([1]), 1), None)

    def test_051_valid(self):
        self.assertEqual(structures.valid("([])"), True)

    def test_052_baseball(self):
        self.assertEqual(structures.baseball(["5", "2", "C", "D", "+"]), 30)

    def test_053_backspace(self):
        self.assertEqual(structures.backspace("ab#", "a"), True)

    def test_054_min_stack(self):
        self.assertEqual(
            structures.min_stack(
                [("push", 3), ("push", 1), ("getMin",), ("pop",), ("top",)]
            ),
            [1, 3],
        )

    def test_055_greater(self):
        self.assertEqual(structures.greater([2, 1], [1, 2]), [-1, 2])

    def test_056_temperatures(self):
        self.assertEqual(structures.temperatures([70, 68, 71]), [2, 1, 0])

    def test_057_rpn(self):
        self.assertEqual(structures.rpn(["-7", "2", "/"]), -3)

    def test_058_simplify(self):
        self.assertEqual(structures.simplify("/a/../b/"), "/b")

    def test_059_queue_ops(self):
        self.assertEqual(
            structures.queue_ops([("push", 2), ("pop",), ("empty",)]), [2, True]
        )

    def test_060_stack_ops(self):
        self.assertEqual(
            structures.stack_ops([("push", 1), ("push", 3), ("pop",)]), [3]
        )

    def test_061_recent(self):
        self.assertEqual(structures.recent([1, 100, 3001, 3002]), [1, 2, 3, 3])

    def test_062_tickets(self):
        self.assertEqual(structures.tickets([2, 3, 2], 2), 6)

    def test_063_depth(self):
        self.assertEqual(structures.depth(structures.Tree(1)), 1)

    def test_064_same(self):
        self.assertEqual(structures.same(structures.Tree(1), structures.Tree(2)), False)

    def test_065_invert(self):
        self.assertEqual(structures.invert(None), None)

    def test_066_balanced(self):
        self.assertEqual(
            structures.balanced(
                structures.Tree(1, structures.Tree(2, structures.Tree(3)))
            ),
            False,
        )

    def test_067_level_order(self):
        self.assertEqual(
            structures.level_order(structures.Tree(1, structures.Tree(2))), [[1], [2]]
        )

    def test_068_right_view(self):
        self.assertEqual(
            structures.right_view(
                structures.Tree(1, structures.Tree(2), structures.Tree(3))
            ),
            [1, 3],
        )

    def test_069_bst(self):
        self.assertEqual(structures.bst(structures.Tree(1, structures.Tree(2))), False)

    def test_070_kth(self):
        self.assertEqual(structures.kth(structures.Tree(2, structures.Tree(1)), 1), 1)

    def test_071_path(self):
        self.assertEqual(graphs.path(3, [(0, 1)], 0, 2), False)

    def test_072_judge(self):
        self.assertEqual(graphs.judge(2, [(1, 2)]), 2)

    def test_073_rooms(self):
        self.assertEqual(graphs.rooms([[1], []]), True)

    def test_074_fill(self):
        self.assertEqual(graphs.fill([[1, 1], [0, 1]], 0, 0, 2), [[2, 2], [0, 2]])

    def test_075_islands(self):
        self.assertEqual(graphs.islands([list("10"), list("01")]), 2)

    def test_076_area(self):
        self.assertEqual(graphs.area([[1, 0], [1, 1]]), 3)

    def test_077_rot(self):
        self.assertEqual(graphs.rot([[2, 1], [1, 1]]), 2)

    def test_078_distances(self):
        self.assertEqual(graphs.distances([[0, 1], [1, 1]]), [[0, 1], [1, 2]])

    def test_079_courses(self):
        self.assertEqual(graphs.courses(2, [(1, 0), (0, 1)]), False)

    def test_080_subsets(self):
        self.assertEqual(graphs.subsets([1]), [[], [1]])

    def test_081_choose(self):
        self.assertEqual(graphs.choose(3, 2), [[1, 2], [1, 3], [2, 3]])

    def test_082_permute(self):
        self.assertEqual(graphs.permute([1, 2]), [[1, 2], [2, 1]])

    def test_083_letters(self):
        self.assertEqual(graphs.letters("2"), ["a", "b", "c"])

    def test_084_sums(self):
        self.assertEqual(graphs.sums([2, 3, 7], 7), [[2, 2, 3], [7]])

    def test_085_parentheses(self):
        self.assertEqual(graphs.parentheses(2), ["(())", "()()"])

    def test_086_stairs(self):
        self.assertEqual(dynamic.stairs(4), 5)

    def test_087_cost(self):
        self.assertEqual(dynamic.cost([10, 15, 20]), 15)

    def test_088_trib(self):
        self.assertEqual(dynamic.trib(4), 4)

    def test_089_rob(self):
        self.assertEqual(dynamic.rob([2, 7, 9, 3, 1]), 12)

    def test_090_circle(self):
        self.assertEqual(dynamic.circle([2, 3, 2]), 3)

    def test_091_earn(self):
        self.assertEqual(dynamic.earn([3, 4, 2]), 6)

    def test_092_max_sum(self):
        self.assertEqual(dynamic.max_sum([-3, -1]), -1)

    def test_093_lis(self):
        self.assertEqual(dynamic.lis([3, 1, 2, 2]), 2)

    def test_094_coins(self):
        self.assertEqual(dynamic.coins([2], 3), -1)

    def test_095_cookies(self):
        self.assertEqual(dynamic.cookies([1, 2], [1]), 1)

    def test_096_jump(self):
        self.assertEqual(dynamic.jump([3, 2, 1, 0, 4]), False)

    def test_097_flowers(self):
        self.assertEqual(dynamic.flowers([1, 0, 0, 0, 1], 1), True)

    def test_098_merge_intervals(self):
        self.assertEqual(dynamic.merge_intervals([[1, 3], [2, 4]]), [[1, 4]])

    def test_099_erase(self):
        self.assertEqual(dynamic.erase([[1, 3], [2, 4]]), 1)

    def test_100_partition(self):
        self.assertEqual(dynamic.partition("abac"), [3, 1])
