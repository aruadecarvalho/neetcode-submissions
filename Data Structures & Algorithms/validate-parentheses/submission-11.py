class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        stack = []
        for l in s:
            if l in close_to_open: 
                if stack and stack[-1] == close_to_open[l]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(l)
        
        return True if not stack else False