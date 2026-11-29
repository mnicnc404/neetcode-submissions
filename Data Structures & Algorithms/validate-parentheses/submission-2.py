class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            try:
                if c == ')' and stack[-1] == '(':
                    stack.pop()
                elif c == ']' and stack[-1] == '[':
                    stack.pop()
                elif c == '}' and stack[-1] == '{':
                    stack.pop()
                elif c in '([{':
                    stack.append(c)
                else:
                    return False
            except IndexError:
                return False
        return not stack
        