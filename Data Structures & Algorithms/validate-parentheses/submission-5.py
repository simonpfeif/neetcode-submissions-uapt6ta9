class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:
            if c == '[' or c == '(' or c == '{':
                stack.append(c)
                continue
            if not stack:
                return False
            elif c == ']' and stack[-1] == '[':
                stack.pop()
                continue
            elif c == '}' and stack[-1] == '{':
                stack.pop()
                continue
            elif c == ')' and stack[-1] == '(':
                stack.pop()
                continue
            else:
                return False
        
        if not stack:
            return True
        else:
            return False
