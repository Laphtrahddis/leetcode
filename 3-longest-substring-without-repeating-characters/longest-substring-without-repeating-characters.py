class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        is_last_seen_and_index = {}
        best = 0
        window_size = 0
        for index, character in enumerate(s):
            window_size+=1
            if character in is_last_seen_and_index and ((index - is_last_seen_and_index[character]) < window_size):
                window_size = index - is_last_seen_and_index[character]
            is_last_seen_and_index[character] = index
            best = max(best, window_size)
        return best
