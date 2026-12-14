# DSA practice · 30 days

100 Python reference implementations with executable examples and a personal study dashboard. OpenAI Codex generated the study materials and reference code. These examples do not represent personal LeetCode submissions or verified solves.

## Start here

1. Download via **Code → Download ZIP**, extract and open **Practice.html**. Start with one problem each day. Mark attempts, record edge cases and export a JSON backup before moving the file. Progress stays local.
2. Try [the starter exercises](START.md) before reading a reference. The blanks in practice.py are intentional.
3. Run `python -m unittest -v` with Python 3.11+ from the project folder. No packages required. See [examples](test_examples.py) for exact inputs and return values.

## Reading the references

Each row links to a problem and a local function. Examples use ordinary Python inputs and return results directly. Some array, grid and node routines mutate their inputs. For design problems, pass a list of operations like [('push', 3), ('top',)] and collect query results. The first bad version takes a predicate. See the [revision guide](REVIEW.md).

Time and space are Big O upper bounds including returned data. n counts input elements or characters across inputs unless specified. m is a second length or column count, k a window or choice size, V and E vertices and edges, h tree height, q query count, A coin amount, M maximum value. Fixed English alphabets and constant-cost arithmetic are assumed. Hash operations assume average costs. Grid bounds use n rows and m columns. Recursion uses Python's call stack and may need an iterative version for deep inputs.


### Day 1 · Hash sets

Problem | Python | Time | Space
---|---|---|---
[contains-duplicate](https://leetcode.com/problems/contains-duplicate/) | [duplicates](arrays.py#L7) | n | n
[valid-anagram](https://leetcode.com/problems/valid-anagram/) | [anagram](arrays.py#L12) | n | n
[two-sum](https://leetcode.com/problems/two-sum/) | [two_sum](arrays.py#L17) | n | n
[intersection-of-two-arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | [intersection](arrays.py#L26) | n | n

### Day 2 · Frequency maps

Problem | Python | Time | Space
---|---|---|---
[ransom-note](https://leetcode.com/problems/ransom-note/) | [ransom](arrays.py#L31) | n | n
[first-unique-character-in-a-string](https://leetcode.com/problems/first-unique-character-in-a-string/) | [unique](arrays.py#L36) | n | n
[majority-element](https://leetcode.com/problems/majority-element/) | [majority](arrays.py#L42) | n | n
[group-anagrams](https://leetcode.com/problems/group-anagrams/) | [groups](arrays.py#L47) | n log n | n

### Day 3 · Array scans

Problem | Python | Time | Space
---|---|---|---
[running-sum-of-1d-array](https://leetcode.com/problems/running-sum-of-1d-array/) | [running](arrays.py#L55) | n | n
[find-pivot-index](https://leetcode.com/problems/find-pivot-index/) | [pivot](arrays.py#L60) | n | 1
[missing-number](https://leetcode.com/problems/missing-number/) | [missing](arrays.py#L71) | n | 1
[move-zeroes](https://leetcode.com/problems/move-zeroes/) | [move_zeroes](arrays.py#L76) | n | 1

### Day 4 · Prefix sums

Problem | Python | Time | Space
---|---|---|---
[range-sum-query-immutable](https://leetcode.com/problems/range-sum-query-immutable/) | [range_sums](arrays.py#L86) | n+q | n+q
[product-of-array-except-self](https://leetcode.com/problems/product-of-array-except-self/) | [products](arrays.py#L92) | n | n
[subarray-sum-equals-k](https://leetcode.com/problems/subarray-sum-equals-k/) | [subarray_sum](arrays.py#L102) | n | n
[contiguous-array](https://leetcode.com/problems/contiguous-array/) | [balanced_bits](arrays.py#L113) | n | n

### Day 5 · Sorting

Problem | Python | Time | Space
---|---|---|---
[merge-sorted-array](https://leetcode.com/problems/merge-sorted-array/) | [merge](arrays.py#L123) | m+n | 1
[squares-of-a-sorted-array](https://leetcode.com/problems/squares-of-a-sorted-array/) | [squares](arrays.py#L135) | n | n
[sort-colors](https://leetcode.com/problems/sort-colors/) | [colors](arrays.py#L150) | n | n
[top-k-frequent-elements](https://leetcode.com/problems/top-k-frequent-elements/) | [frequent](arrays.py#L157) | n | n

### Day 6 · Two pointers

Problem | Python | Time | Space
---|---|---|---
[reverse-string](https://leetcode.com/problems/reverse-string/) | [reverse](windows.py#L7) | n | 1
[valid-palindrome](https://leetcode.com/problems/valid-palindrome/) | [palindrome](windows.py#L13) | n | n
[two-sum-ii-input-array-is-sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | [sorted_pair](windows.py#L19) | n | 1

### Day 7 · Pointer decisions

Problem | Python | Time | Space
---|---|---|---
[remove-duplicates-from-sorted-array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | [deduplicate](windows.py#L33) | n | 1
[container-with-most-water](https://leetcode.com/problems/container-with-most-water/) | [water](windows.py#L43) | n | 1
[3sum](https://leetcode.com/problems/3sum/) | [triples](windows.py#L56) | n² | n²

### Day 8 · Fixed windows

Problem | Python | Time | Space
---|---|---|---
[maximum-average-subarray-i](https://leetcode.com/problems/maximum-average-subarray-i/) | [average](windows.py#L74) | n | k
[maximum-number-of-vowels-in-a-substring-of-given-length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | [vowels](windows.py#L83) | n | n
[permutation-in-string](https://leetcode.com/problems/permutation-in-string/) | [permutation](windows.py#L88) | n | 1

### Day 9 · Variable windows

Problem | Python | Time | Space
---|---|---|---
[best-time-to-buy-and-sell-stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | [profit](windows.py#L101) | n | 1
[minimum-size-subarray-sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | [shortest](windows.py#L111) | n | 1
[longest-substring-without-repeating-characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [distinct](windows.py#L124) | n | n

### Day 10 · Window counts

Problem | Python | Time | Space
---|---|---|---
[fruit-into-baskets](https://leetcode.com/problems/fruit-into-baskets/) | [fruit](windows.py#L135) | n | 1
[max-consecutive-ones-iii](https://leetcode.com/problems/max-consecutive-ones-iii/) | [ones](windows.py#L150) | n | 1
[longest-repeating-character-replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | [replacement](windows.py#L162) | n | 1

### Day 11 · Binary search

Problem | Python | Time | Space
---|---|---|---
[binary-search](https://leetcode.com/problems/binary-search/) | [binary](search.py#L20) | log n | 1
[search-insert-position](https://leetcode.com/problems/search-insert-position/) | [insert](search.py#L26) | log n | 1
[sqrtx](https://leetcode.com/problems/sqrtx/) | [sqrt](search.py#L31) | log x | 1

### Day 12 · Search boundaries

Problem | Python | Time | Space
---|---|---|---
[first-bad-version](https://leetcode.com/problems/first-bad-version/) | [first_bad](search.py#L44) | log n | 1
[find-first-and-last-position-of-element-in-sorted-array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | [bounds](search.py#L57) | log n | 1
[search-a-2d-matrix](https://leetcode.com/problems/search-a-2d-matrix/) | [matrix](search.py#L63) | log(nm) | 1

### Day 13 · Search by condition

Problem | Python | Time | Space
---|---|---|---
[find-minimum-in-rotated-sorted-array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | [minimum](search.py#L69) | log n | 1
[search-in-rotated-sorted-array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | [rotated](search.py#L82) | log n | 1
[koko-eating-bananas](https://leetcode.com/problems/koko-eating-bananas/) | [speed](search.py#L101) | n log M | 1

### Day 14 · Linked lists

Problem | Python | Time | Space
---|---|---|---
[reverse-linked-list](https://leetcode.com/problems/reverse-linked-list/) | [reverse_list](search.py#L106) | n | 1
[middle-of-the-linked-list](https://leetcode.com/problems/middle-of-the-linked-list/) | [middle](search.py#L114) | n | 1
[merge-two-sorted-lists](https://leetcode.com/problems/merge-two-sorted-lists/) | [merge_lists](search.py#L123) | n | 1

### Day 15 · Fast and slow pointers

Problem | Python | Time | Space
---|---|---|---
[linked-list-cycle](https://leetcode.com/problems/linked-list-cycle/) | [cycle](search.py#L136) | n | 1
[palindrome-linked-list](https://leetcode.com/problems/palindrome-linked-list/) | [list_palindrome](search.py#L147) | n | n
[remove-nth-node-from-end-of-list](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | [remove_last_n](search.py#L156) | n | 1

### Day 16 · Stacks

Problem | Python | Time | Space
---|---|---|---
[valid-parentheses](https://leetcode.com/problems/valid-parentheses/) | [valid](structures.py#L28) | n | n
[baseball-game](https://leetcode.com/problems/baseball-game/) | [baseball](structures.py#L40) | n | n
[backspace-string-compare](https://leetcode.com/problems/backspace-string-compare/) | [backspace](structures.py#L55) | n | n
[min-stack](https://leetcode.com/problems/min-stack/) | [min_stack](structures.py#L70) | n | n

### Day 17 · Stack patterns

Problem | Python | Time | Space
---|---|---|---
[next-greater-element-i](https://leetcode.com/problems/next-greater-element-i/) | [greater](structures.py#L84) | n | n
[daily-temperatures](https://leetcode.com/problems/daily-temperatures/) | [temperatures](structures.py#L95) | n | n
[evaluate-reverse-polish-notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | [rpn](structures.py#L107) | n | n
[simplify-path](https://leetcode.com/problems/simplify-path/) | [simplify](structures.py#L127) | n | n

### Day 18 · Queues

Problem | Python | Time | Space
---|---|---|---
[implement-queue-using-stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | [queue_ops](structures.py#L139) | n | n
[implement-stack-using-queues](https://leetcode.com/problems/implement-stack-using-queues/) | [stack_ops](structures.py#L157) | n² | n
[number-of-recent-calls](https://leetcode.com/problems/number-of-recent-calls/) | [recent](structures.py#L173) | n | n
[time-needed-to-buy-tickets](https://leetcode.com/problems/time-needed-to-buy-tickets/) | [tickets](structures.py#L185) | n | 1

### Day 19 · Tree recursion

Problem | Python | Time | Space
---|---|---|---
[maximum-depth-of-binary-tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | [depth](structures.py#L190) | n | h
[same-tree](https://leetcode.com/problems/same-tree/) | [same](structures.py#L195) | n | h
[invert-binary-tree](https://leetcode.com/problems/invert-binary-tree/) | [invert](structures.py#L202) | n | h
[balanced-binary-tree](https://leetcode.com/problems/balanced-binary-tree/) | [balanced](structures.py#L209) | n | h

### Day 20 · Tree traversal

Problem | Python | Time | Space
---|---|---|---
[binary-tree-level-order-traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | [level_order](structures.py#L222) | n | n
[binary-tree-right-side-view](https://leetcode.com/problems/binary-tree-right-side-view/) | [right_view](structures.py#L227) | n | n
[validate-binary-search-tree](https://leetcode.com/problems/validate-binary-search-tree/) | [bst](structures.py#L232) | n | h
[kth-smallest-element-in-a-bst](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | [kth](structures.py#L242) | h+k | h

### Day 21 · Graph traversal

Problem | Python | Time | Space
---|---|---|---
[find-if-path-exists-in-graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | [path](graphs.py#L46) | V+E | V+E
[find-the-town-judge](https://leetcode.com/problems/find-the-town-judge/) | [judge](graphs.py#L55) | V+E | V
[keys-and-rooms](https://leetcode.com/problems/keys-and-rooms/) | [rooms](graphs.py#L64) | V+E | V

### Day 22 · Grid traversal

Problem | Python | Time | Space
---|---|---|---
[flood-fill](https://leetcode.com/problems/flood-fill/) | [fill](graphs.py#L69) | nm | nm
[number-of-islands](https://leetcode.com/problems/number-of-islands/) | [islands](graphs.py#L75) | nm | nm
[max-area-of-island](https://leetcode.com/problems/max-area-of-island/) | [area](graphs.py#L80) | nm | nm

### Day 23 · Graph distances

Problem | Python | Time | Space
---|---|---|---
[rotting-oranges](https://leetcode.com/problems/rotting-oranges/) | [rot](graphs.py#L85) | nm | nm
[01-matrix](https://leetcode.com/problems/01-matrix/) | [distances](graphs.py#L98) | nm | nm
[course-schedule](https://leetcode.com/problems/course-schedule/) | [courses](graphs.py#L115) | V+E | V+E

### Day 24 · Backtracking

Problem | Python | Time | Space
---|---|---|---
[subsets](https://leetcode.com/problems/subsets/) | [subsets](graphs.py#L131) | n 2ⁿ | n 2ⁿ
[combinations](https://leetcode.com/problems/combinations/) | [choose](graphs.py#L139) | n+k C(n,k) | n+k C(n,k)
[permutations](https://leetcode.com/problems/permutations/) | [permute](graphs.py#L144) | n n! | n n!

### Day 25 · Choice trees

Problem | Python | Time | Space
---|---|---|---
[letter-combinations-of-a-phone-number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | [letters](graphs.py#L149) | n 4ⁿ | n 4ⁿ
[combination-sum](https://leetcode.com/problems/combination-sum/) | [sums](graphs.py#L158) | (n+1)^(target+1) | (n+1)^(target+1)
[generate-parentheses](https://leetcode.com/problems/generate-parentheses/) | [parentheses](graphs.py#L177) | n 4ⁿ | n 4ⁿ

### Day 26 · Dynamic programming

Problem | Python | Time | Space
---|---|---|---
[climbing-stairs](https://leetcode.com/problems/climbing-stairs/) | [stairs](dynamic.py#L7) | n | 1
[min-cost-climbing-stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | [cost](dynamic.py#L15) | n | 1
[n-th-tribonacci-number](https://leetcode.com/problems/n-th-tribonacci-number/) | [trib](dynamic.py#L23) | n | 1

### Day 27 · State transitions

Problem | Python | Time | Space
---|---|---|---
[house-robber](https://leetcode.com/problems/house-robber/) | [rob](dynamic.py#L31) | n | 1
[house-robber-ii](https://leetcode.com/problems/house-robber-ii/) | [circle](dynamic.py#L39) | n | n
[delete-and-earn](https://leetcode.com/problems/delete-and-earn/) | [earn](dynamic.py#L44) | n+M | M

### Day 28 · Sequence problems

Problem | Python | Time | Space
---|---|---|---
[maximum-subarray](https://leetcode.com/problems/maximum-subarray/) | [max_sum](dynamic.py#L52) | n | 1
[longest-increasing-subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | [lis](dynamic.py#L62) | n log n | n
[coin-change](https://leetcode.com/problems/coin-change/) | [coins](dynamic.py#L74) | n A | A

### Day 29 · Greedy choices

Problem | Python | Time | Space
---|---|---|---
[assign-cookies](https://leetcode.com/problems/assign-cookies/) | [cookies](dynamic.py#L83) | n log n | n
[jump-game](https://leetcode.com/problems/jump-game/) | [jump](dynamic.py#L93) | n | 1
[can-place-flowers](https://leetcode.com/problems/can-place-flowers/) | [flowers](dynamic.py#L103) | n | 1

### Day 30 · Mock interview

Problem | Python | Time | Space
---|---|---|---
[merge-intervals](https://leetcode.com/problems/merge-intervals/) | [merge_intervals](dynamic.py#L112) | n log n | n
[non-overlapping-intervals](https://leetcode.com/problems/non-overlapping-intervals/) | [erase](dynamic.py#L123) | n log n | n
[partition-labels](https://leetcode.com/problems/partition-labels/) | [partition](dynamic.py#L135) | n | n
