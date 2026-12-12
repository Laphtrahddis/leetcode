# [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/)

**Difficulty:** Medium · **Topic:** Sliding Window · **Solved:** 2026-12-12 · **Language:** Python3

**Approach:** keep the last index of each fruit type in the window. When a third type arrives, evict the type whose last index is smallest; the new window length is `index - evicted_last_index`.

**Complexity:** O(n) time, O(1) space (at most 3 keys).
