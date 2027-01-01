# D.S.Algo

A personal, day-by-day record of my Data Structures and Algorithms practice in C++ and Python. Each solution focuses on a clear approach, readable code, and the reasoning behind it.

## Solved Problems

| Day | Problem | Pattern | Time | Extra Space |
| --- | --- | --- | --- | --- |
| [Day 83](Day-83/SlidingWindowMedian.py) | [#480 — Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | Two Heaps + Lazy Deletion | O(n log n) | O(n) |\n| [Day 82](Day-82/FindMedianFromDataStream.py) | [#295 — Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Two Heaps (Max Heap + Min Heap) | O(log n) add, O(1) median | O(n) |
| [Day 81](Day-81/CourseScheduleIII.py) | [#630 — Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | Greedy + Sorting + Max Heap | O(n log n) | O(n) |
| [Day 80](Day-80/IPO.py) | [#502 — IPO](https://leetcode.com/problems/ipo/) | Greedy + Sorting + Max Heap | O(n log n + k log n) | O(n) |
| [Day 79](Day-79/MinimumNumberOfRefuelingStops.py) | [#871 — Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | Greedy + Max Heap | O(n log n) | O(n) |\n| [Day 78](Day-78/ReorganizeString.py) | [#767 — Reorganize String](https://leetcode.com/problems/reorganize-string/) | Greedy + Max Heap | O(n log k) | O(k) |\n| [Day 77](Day-77/TaskScheduler.py) | [#621 — Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Greedy + Frequency Counting | O(n + 26) | O(26) |
| [Day 76](Day-76/LastStoneWeight.py) | [#1046 — Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Max Heap | O(n log n) | O(n) |
| [Day 75](Day-75/TheKWeakestRowsInAMatrix.py) | [#1337 — The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix/) | Binary Search + Sorting | O(m log n + m log m) | O(m) |
| [Day 74](Day-74/FindKClosestElements.py) | [#658 — Find K Closest Elements](https://leetcode.com/problems/find-k-closest-elements/) | Binary Search on Window | O(log(n - k + 1)) | O(1) |
| [Day 73](Day-73/KClosestPointsToOrigin.py) | [#973 — K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Max Heap + Squared Distance | O(n log(k + 1)) | O(k) |
| [Day 72](Day-72/TopKFrequentWords.py) | [#692 — Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Hash Map + Heap | O(n + u log(k + 1)) | O(u + k) |
| [Day 71](Day-71/TopKFrequentElements.py) | [#347 — Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Hash Map + Bucket Sort | O(n) | O(n) |
| [Day 70](Day-70/KthLargestElementInAnArray.py) | [#215 — Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Min Heap | O(n log(k + 1)) | O(k) |
| [Day 69](Day-69/KthSmallestNumberInMultiplicationTable.py) | [#668 — Kth Smallest Number in Multiplication Table](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/) | Binary Search + Mathematical Counting | O(min(m,n) log(mn + 1)) | O(1) |
| [Day 68](Day-68/KthSmallestElementInASortedMatrix.py) | [#378 — Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Binary Search + Staircase Search | O(n log(R + 1)) | O(1) |
| [Day 67](Day-67/SearchA2DMatrixII.py) | [#240 — Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Staircase Search | O(m + n) | O(1) |
| [Day 66](Day-66/SearchA2DMatrix.py) | [#74 — Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Binary Search | O(log(m × n)) | O(1) |
| [Day 65](Day-65/SplitArrayLargestSum.py) | [#410 — Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Binary Search + Greedy | O(n(1 + log(S + 1))) | O(1) |
| [Day 64](Day-64/CapacityToShipPackagesWithinDDays.py) | [#1011 — Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Binary Search + Greedy | O(n log(S + 1)) | O(1) |
| [Day 63](Day-63/MaximumCandiesAllocatedToKChildren.py) | [#2226 — Maximum Candies Allocated to K Children](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/) | Binary Search on Answer | O(n log(M + 1)) | O(1) |
| [Day 62](Day-62/HIndexII.py) | [#275 — H-Index II](https://leetcode.com/problems/h-index-ii/) | Binary Search | O(log n) | O(1) |
| [Day 61](Day-61/MinimumNumberOfDaysToMakeMBouquets.py) | [#1482 — Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Binary Search + Greedy | O(n log(D + 1)) | O(1) |
| [Day 60](Day-60/KokoEatingBananas.py) | [#875 — Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Binary Search on Answer | O(n log M) | O(1) |
| [Day 59](Day-59/SearchInRotatedSortedArray.py) | [#33 — Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Modified Binary Search | O(log n) | O(1) |
| [Day 58](Day-58/FindMinimumInRotatedSortedArray.py) | [#153 — Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Modified Binary Search | O(log n) | O(1) |
| [Day 57](Day-57/FindPeakElement.py) | [#162 — Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Modified Binary Search | O(log n) | O(1) |
| [Day 56](Day-56/PeakIndexInMountainArray.py) | [#852 — Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array/) | Modified Binary Search | O(log n) | O(1) |
| [Day 55](Day-55/FindFirstAndLastPosition.py) | [#34 — Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Modified Binary Search | O(log n) | O(1) |
| [Day 55](Day-55/BinarySearch.py) | [#704 — Binary Search](https://leetcode.com/problems/binary-search/) | Iterative Binary Search | O(log n) | O(1) |
| [Day 54](Day-54/RansomNote.py) | [#383 — Ransom Note](https://leetcode.com/problems/ransom-note/) | Hash Map + Frequency Counting | O(n + m) | O(1) |
| [Day 53](Day-53/LongestPalindrome.py) | [#409 — Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | Hash Map + Frequency Counting | O(n) | O(1) |
| [Day 52](Day-52/MaximumNumberOfBalloons.py) | [#1189 — Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | Hash Map + Frequency Counting | O(n) | O(1) |
| [Day 51](Day-51/FirstUniqueCharacterInAString.py) | [#387 — First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | Hash Map + Frequency Counting | O(n) | O(1) |
| [Day 50](Day-50/RemoveKDigits.py) | [#402 — Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Greedy + Monotonic Stack | O(n) | O(n) |
| [Day 49](Day-49/SimplifyPath.py) | [#71 — Simplify Path](https://leetcode.com/problems/simplify-path/) | Stack + String Manipulation | O(n) | O(n) |
| [Day 48](Day-48/RemoveAllAdjacentDuplicatesInStringII.py) | [#1209 — Remove All Adjacent Duplicates in String II](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/) | Stack + Character Counts | O(n) | O(n) |
| [Day 48](Day-48/RemoveNodesFromLinkedList.py) | [#2487 — Remove Nodes From Linked List](https://leetcode.com/problems/remove-nodes-from-linked-list/) | Reverse Linked List + Running Maximum | O(n) | O(1) |
| [Day 47](Day-47/DailyTemperatures.py) | [#739 — Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Monotonic Stack | O(n) | O(n) |
| [Day 47](Day-47/NextGreaterElementII.py) | [#503 — Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Circular Array + Monotonic Stack | O(n) | O(n) |
| [Day 46](Day-46/ValidParentheses.py) | [#20 — Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Stack + Bracket Matching | O(n) | O(n) |
| [Day 46](Day-46/RemoveAllAdjacentDuplicatesInString.py) | [#1047 — Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Stack | O(n) | O(n) |
| [Day 45](Day-45/RotateList.py) | [#61 — Rotate List](https://leetcode.com/problems/rotate-list/) | Linked List + Circular Connection | O(n) | O(1) |
| [Day 45](Day-45/ReverseNodesInEvenLengthGroups.py) | [#2074 — Reverse Nodes in Even Length Groups](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/) | Linked List Group Traversal + Iterative Reversal | O(n) | O(1) |
| [Day 44](Day-44/ReverseNodesInKGroup.py) | [#25 — Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Iterative Linked List Reversal | O(n) | O(1) |
| [Day 44](Day-44/SwapNodesInPairs.py) | [#24 — Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | Iterative Pointer Rewiring | O(n) | O(1) |
| [Day 43](Day-43/MedianOfTwoSortedArrays.py) | [#4 — Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Binary Search + Partitioning | O(log(min(m, n))) | O(1) |
| [Day 42](Day-42/ReverseLinkedList.py) | [#206 — Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Linked List Reversal (Iterative + Recursive) | O(n) | O(1) iterative; O(n) recursive |
| [Day 42](Day-42/ReverseLinkedListII.py) | [#92 — Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Linked List Reversal (One-pass Head Insertion) | O(n) | O(1) |
| [Day 41](Day-41/IntervalListIntersections.py) | [#986 — Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Two Pointers | O(n + m) | O(1) |
| [Day 40](Day-40/InsertInterval.py) | [#57 — Insert Interval](https://leetcode.com/problems/insert-interval/) | Two Pointers + Interval Merging | O(n) | O(n) |
| [Day 39](Day-39/MergeIntervals.py) | [#56 — Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Sorting + Greedy | O(n log n) | O(n) |
| [Day 38](Day-38/CountOfRangeSum.py) | [#327 — Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/) | Prefix Sum + Merge Sort | O(n log n) | O(n) |
| [Day 37](Day-37/ShortestSubarrayWithSumAtLeastK.py) | [#862 — Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Prefix Sum + Monotonic Deque | O(n) | O(n) |
| [Day 36](Day-36/ContiguousArray.py) | [#525 — Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Prefix Sum + Hash Map | O(n) | O(n) |
| [Day 35](Day-35/SubarraySumsDivisibleByK.cpp) | [#974 — Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Prefix Sum + Remainder Frequency | O(n) | O(k) |
| [Day 34](Day-34/FindPivotIndex.cpp) | [#724 — Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Prefix Sum | O(n) | O(1) |
| [Day 33](Day-33/SubarraySumEqualsK.cpp) | [#560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Prefix Sum + Hash Map | O(n) average | O(n) |
| [Day 32](Day-32/MaximumSumCircularSubarray.cpp) | [#918 — Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Kadane’s Algorithm (Maximum + Minimum Subarray Sum) | O(n) | O(1) |
| [Day 31](Day-31/MaximumAbsoluteSumOfAnySubarray.cpp) | [#1749 — Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/) | Kadane’s Algorithm (Maximum + Minimum Subarray Sum) | O(n) | O(1) |
| [Day 30](Day-30/MaximumSubarraySumWithOneDeletion.cpp) | [#1186 — Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/) | Dynamic Programming (Kadane’s Algorithm + One Deletion) | O(n) | O(1) |
| [Day 29](Day-29/MaximumProductSubarray.cpp) | [#152 — Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Dynamic Programming (Max/Min Product) | O(n) | O(1) |
| [Day 28](Day-28/MaximumSubarray.cpp) | [#53 — Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Kadane’s Algorithm | O(n) | O(1) |
| [Day 27](Day-27/SubstringWithConcatenationOfAllWords.cpp) | [#30 — Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | Sliding Window + Hash Map | O(n · L) expected | O(k · L) |
| [Day 26](Day-26/FindAllAnagramsInAString.cpp) | [#438 — Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Fixed-Size Sliding Window + Frequency Array | O(n + k) | O(1) |
| [Day 25](Day-25/PermutationInString.cpp) | [#567 — Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Fixed-Size Sliding Window + Frequency Array | O(m + n) | O(1) |
| [Day 24](Day-24/MinimumWindowSubstring.cpp) | [#76 — Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Sliding Window + Frequency Array | O(m + n) | O(1) |
| [Day 1](Day-01/TwoSumII.cpp) | [#167 — Two Sum II: Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Two Pointers | O(n) | O(1) |
| [Day 2](Day-02/RemoveDuplicatesFromSortedList.cpp) | [#83 — Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Linked List | O(n) | O(1) |
| [Day 3](Day-03/SquaresOfASortedArray.cpp) | [#977 — Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Two Pointers | O(n) | O(n) |
| [Day 4](Day-04/RemoveDuplicatesFromSortedArray.cpp) | [#26 — Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Two Pointers | O(n) | O(1) |
| [Day 5](Day-05/3Sum.cpp) | [#15 — 3Sum](https://leetcode.com/problems/3sum/) | Sorting + Two Pointers | O(n²) | O(1) |
| [Day 6](Day-06/3SumClosest.cpp) | [#16 — 3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Sorting + Two Pointers | O(n²) | O(1) |
| [Day 7](Day-07/SubarrayProductLessThanK.cpp) | [#713 — Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Sliding Window | O(n) | O(1) |
| [Day 8](Day-08/SortColors.cpp) | [#75 — Sort Colors](https://leetcode.com/problems/sort-colors/) | Dutch National Flag / Three Pointers | O(n) | O(1) |
| [Day 9](Day-09/4Sum.cpp) | [#18 — 4Sum](https://leetcode.com/problems/4sum/) | Sorting + Two Pointers | O(n³) | O(1) extra space* |
| [Day 10](Day-10/LinkedListCycle.cpp) | [#141 — Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Floyd’s Cycle Detection / Two Pointers | O(n) | O(1) |
| [Day 11](Day-11/RemoveDuplicatesFromSortedArrayII.cpp) | [#80 — Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) | Two Pointers | O(n) | O(1) |
| [Day 12](Day-12/HappyNumber.cpp) | [#202 — Happy Number](https://leetcode.com/problems/happy-number/) | Floyd’s Cycle Detection | O(log n) per transformation sequence | O(1) |
| [Day 13](Day-13/FindDuplicateNumber.cpp) | [#287 — Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Floyd’s Cycle Detection / Linked List Cycle | O(n) | O(1) |
| [Day 14](Day-14/MiddleOfTheLinkedList.cpp) | [#876 — Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Fast and Slow Pointers | O(n) | O(1) |
| [Day 15](Day-15/PalindromeLinkedList.cpp) | [#234 — Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Fast and Slow Pointers + List Reversal | O(n) | O(1) |
| [Day 16](Day-16/ReorderList.cpp) | [#143 — Reorder List](https://leetcode.com/problems/reorder-list/) | Find Middle + Reverse + Merge | O(n) | O(1) |
| [Day 17](Day-17/CircularArrayLoop.cpp) | [#457 — Circular Array Loop](https://leetcode.com/problems/circular-array-loop/) | Floyd’s Cycle Detection + Direction Check | O(n) | O(1) |
| [Day 18](Day-18/MinimumSizeSubarraySum.cpp) | [#209 — Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Sliding Window | O(n) | O(1) |
| [Day 19](Day-19/LinkedListCycleII.cpp) | [#142 — Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Floyd’s Cycle Detection | O(n) | O(1) |
| [Day 20](Day-20/FruitIntoBaskets.cpp) | [#904 — Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Sliding Window + Hash Map | O(n) average | O(1) |
| [Day 21](Day-21/LongestSubstringWithoutRepeatingCharacters.cpp) | [#3 — Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Sliding Window + Hash Map | O(n) average | O(min(n, charset)) |
| [Day 22](Day-22/LongestRepeatingCharacterReplacement.cpp) | [#424 — Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Sliding Window + Frequency Array | O(n) | O(1) |
| [Day 23](Day-23/MaxConsecutiveOnesIII.cpp) | [#1004 — Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Sliding Window + Two Pointers | O(n) | O(1) |

## Progress

**90 problems solved**

I’m keeping this repository as a practical learning log: one problem at a time, with solutions that are easy to revisit and understand. I’ll continue adding new problems as I work through DSA patterns and improve my problem-solving skills.

*The complexity excludes the space required to store the returned quadruplets.
