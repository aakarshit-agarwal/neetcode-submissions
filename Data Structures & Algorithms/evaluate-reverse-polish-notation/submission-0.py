class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        char_stack = []
        operations = '+-*/'
        for each in tokens:
            if each in operations:
                second = char_stack[-1]
                first = char_stack[-2]
                char_stack.pop()
                char_stack.pop()
                result = 0
                if each == '+':
                    result = first + second
                elif each == '*':
                    result = first * second
                elif each == '/':
                    result = first / second
                else:
                    result = first - second
                char_stack.append(int(result))
            else:
                char_stack.append(int(each))

        return char_stack[-1]