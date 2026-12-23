class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = '[({'

        bracket_stack = []


        for i in range(len(s)):
            if s[i] in open_brackets:
                bracket_stack.append(s[i])
            elif len(bracket_stack) > 0:
                top = bracket_stack[-1]
                if (s[i] == ']' and top == '[') or (s[i] == '}' and top == '{') or (s[i] == ')' and top == '('):
                    bracket_stack.pop()
                else:
                    return False
            else:
                return False
        
        if len(bracket_stack) > 0:
            return False

        return True
