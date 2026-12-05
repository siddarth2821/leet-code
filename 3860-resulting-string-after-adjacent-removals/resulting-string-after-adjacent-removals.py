class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                distance = abs(ord(ch) - ord(stack[-1]))
                if distance == 1 or distance == 25:
                    stack.pop()
                    continue
            stack.append(ch)

        return "".join(stack)
        