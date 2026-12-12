class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}        
        maxLen = 0
        start = 0
        end = 0
        while end < len(s):
            counts[s[end]] = counts.get(s[end], 0) + 1      
            if (end - start + 1) - max(counts.values()) <= k:
                maxLen = max(maxLen, end - start + 1)
            else:
                counts[s[start]] -= 1                        
                start += 1
            end += 1
        return maxLen
