class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            '(': ')',
            '[': ']',
            '{': '}'
        }

        for c in s:
            if len(stack) == 0:
                stack.append(c)
                continue
            if (stack[-1] in pairs) and (c == pairs[stack[-1]]):
                stack.pop()
            else:
                stack.append(c)
        
        return len(stack) == 0

        