class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in ['{','(','[']:
                stack.append(i)
            else:
                if not stack:
                    return False 
                res = stack.pop()
                if i == "}" and res != "{":
                    return False
                if i == "]" and res != "[":
                    return False
                if i == ")" and res != "(":
                    return False
        return True if not stack else False