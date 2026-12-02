class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            match s[i]:
                case "(":
                    stack.append("(")
                case "{":
                    stack.append("{")
                case "[":
                    stack.append("[")
                case ")":
                    if not stack or stack.pop() != "(":
                        return False
                case "}":
                    if not stack or stack.pop() != "{":
                        return False
                case "]":
                    if not stack or stack.pop() != "[":
                        return False
        if len(stack) == 0:
            return True
        else:
            return False