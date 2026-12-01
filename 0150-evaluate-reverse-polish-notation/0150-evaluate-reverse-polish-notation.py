class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token in '+-*/':
                num1 = int(stack.pop())
                num2 = int(stack.pop())
                match token:
                    case '+':
                        stack.append(num2 + num1)
                    case '-':
                        stack.append(num2 - num1)
                    case '*':
                        stack.append(num2 * num1)
                    case '/':
                        stack.append(int(num2 / num1))
            else:
                stack.append(token)
        return int(stack[0])   