class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brack_map = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        for bracket in s:
            if bracket not in brack_map:
                stack.append(bracket)
            else:
                if not stack or not stack[-1] == brack_map[bracket]:
                    return False
                stack.pop()
        return not stack
                
                

