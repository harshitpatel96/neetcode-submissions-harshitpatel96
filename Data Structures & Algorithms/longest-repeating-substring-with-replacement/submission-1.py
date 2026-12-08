from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)

        l = 0
        r = 0
        char_map = defaultdict(int)
        max_f = 0
        max_len = 0
        while r < n:
            char_map[s[r]] += 1
            max_f = max(max_f, char_map[s[r]])
            while r - l + 1 - max_f > k:
                char_map[s[l]] -= 1
                l += 1
            max_len = max(max_len, r - l + 1)
            r += 1
        
        return max_len


        
