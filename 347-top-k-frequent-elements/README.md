# [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)

**Difficulty:** Medium · **Topic:** Arrays & Hashing · **Solved:** 2026-12-12 · **Language:** Python3

**Approach:** count each number in a dict, then k times: take the key with the biggest count (`max(count, key=count.get)`), append it, and pop it.

**Complexity:** O(n·k) time, O(n) space.
