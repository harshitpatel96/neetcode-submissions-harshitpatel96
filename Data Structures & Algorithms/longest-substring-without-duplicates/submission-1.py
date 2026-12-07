class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        zxyshnjxzpolmkawqs
          i     j
        """
        return self.optimal_soln(s)

    
    def subomptimal_soln(self, s):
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
    
    def optimal_soln(self, s):
        hashmap = {}
        l = 0
        maxlen = 0
        
        for r in range(len(s)):
            if s[r] in hashmap:
                l = max(hashmap[s[r]] + 1, l)

            hashmap[s[r]] = r
            maxlen = max(maxlen, r-l+1)

        return maxlen