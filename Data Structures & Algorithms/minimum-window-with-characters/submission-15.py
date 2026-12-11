from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Empty t: nothing to match, so return "" right away.
        if t == "":
            return ""

        # countT: how many of each char t requires, e.g. "xyzz" -> {x:1, y:1, z:2}
        # window: counts of every char in the current window s[l..r]
        #         (includes chars that aren't in t)
        countT, window = {}, {}
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        # have: distinct chars whose required count the window currently meets
        # need: distinct chars that must be met
        # The window is valid exactly when have == need.
        have, need = 0, len(countT)

        # Best window found so far, as indices [l, r] plus its length.
        # resLen starts at infinity so the first valid window always wins.
        res, resLen = [-1, -1], float("infinity")
        l = 0

        # Expand: r moves right one char at a time.
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            # have goes up only at the exact moment c reaches its requirement.
            # Using == rather than >= stops extra copies from counting twice:
            # with t = "xyzz", the 3rd 'z' doesn't increment have again.
            if c in countT and window[c] == countT[c]:
                have += 1

            # Contract: the window is valid, so shrink from the left while it stays valid.
            while have == need:
                # Record the current window if it's the smallest so far.
                # Only indices are stored; no slicing here.
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                # Remove s[l] from the window.
                window[s[l]] -= 1

                # If s[l] is a required char and now falls below its requirement,
                # the window is no longer valid. have drops and the while loop exits.
                # Chars not in t just get decremented and change nothing.
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1

        # Slice once at the end. resLen still being infinity means no valid window existed.
        l, r = res
        return s[l : r + 1] if resLen != float("infinity") else ""