# [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)

**Difficulty:** Medium · **Topic:** Sliding Window · **Solved:** 2026-12-12 · **Language:** Python3

**Approach:** sliding window with a running letter-count dict. A window is valid when `length - count of most common letter <= k`; when it breaks, drop the letter at `start` and slide start forward.

**Complexity:** O(26·n) = O(n) time, O(26) space.
