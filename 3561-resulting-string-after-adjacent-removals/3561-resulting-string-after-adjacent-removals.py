class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack:
                if abs(ord(ch)-ord(stack[-1])) in (1, 25):
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)

        return ''.join(stack)