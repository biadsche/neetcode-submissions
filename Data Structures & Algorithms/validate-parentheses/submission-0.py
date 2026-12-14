class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2!=0:
            return False  

        brackets = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        stack = []
        for b in s:
            if b in brackets.values():
                stack.append(b)
            else:
                if not stack or stack[-1] != brackets[b]:
                    return False
                stack.pop()

        return len(stack) == 0  


        