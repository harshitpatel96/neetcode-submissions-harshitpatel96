class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        zxyshnjxzpolmkawqs
          i     j
        """

        seen = set()
        i = 0
        j = 0
        maxlen = 0
        while j < len(s):
            if s[j] not in seen:
                seen.add(s[j])
                j += 1
                maxlen = max(maxlen, j-i)
            else:
                while s[j] in seen and i < j:
                    seen.remove(s[i])
                    i += 1
        
        return maxlen
                