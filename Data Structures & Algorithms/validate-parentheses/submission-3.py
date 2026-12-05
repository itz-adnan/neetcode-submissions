class Solution:
    def isValid(self, s: str) -> bool:
        openB = []
        for c in s:
            if c == '(':
                openB.append(c)
            elif c == '{':
                openB.append(c)
            elif c == '[':
                openB.append(c)
            elif c == ')':
                if not openB:
                    return False
                if openB.pop() != '(':
                    return False
            elif c == '}':
                if not openB:
                    return False
                if openB.pop() != '{':
                    return False
            elif c == ']':
                if not openB:
                    return False
                if openB.pop() != '[':
                    return False
        if openB:
            return False
        return True