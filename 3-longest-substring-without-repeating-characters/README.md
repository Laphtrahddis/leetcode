# [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

**Difficulty:** Medium · **Topic:** Sliding Window · **Solved:** 2026-12-12 · **Language:** Python3

**Approach:** remember the last index of each character. Grow the window by one each step; if the current character was seen inside the window, shrink the window to the distance from its last occurrence.

**Complexity:** O(n) time, O(k) space (k = distinct characters).
