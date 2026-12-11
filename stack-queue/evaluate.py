from stack import Stack

INT_MIN = -2 ** 31
INT_MAX = 2 ** 31 - 1


class Evaluate():
    def is_operator(self, op):
        if op == "+" or op == "-" or op == "*" or op == "/":
            return True
        return False

    def tokenize(self, exp):
        # split into numbers and operators, skipping white space
        tokens = []
        i = 0
        while i < len(exp):
            ch = exp[i]
            if ch.isspace():
                i += 1
            elif ch in "0123456789":
                start = i
                while i < len(exp) and exp[i] in "0123456789":
                    i += 1
                tokens.append(exp[start:i])
            elif self.is_operator(ch):
                tokens.append(ch)
                i += 1
            else:
                raise ValueError(f"Invalid character: {ch!r}")
        return tokens

    def solve_exp(self, str_exp):
        stack = Stack()
        tokens = self.tokenize(str_exp)
        prev_sign = "+"
        i = 0

        if not tokens:
            raise ValueError("Empty expression")

        while i < len(tokens):
            # a + or - right before a number is that number's sign
            sign = 1
            if tokens[i] in "+-" and i + 1 < len(tokens) and tokens[i + 1].isdigit():
                if tokens[i] == "-":
                    sign = -1
                i += 1

            if not tokens[i].isdigit():
                raise ValueError(f"Expected a number, got {tokens[i]!r}")
            number = sign * int(tokens[i])
            if number < INT_MIN or number > INT_MAX:
                raise ValueError(f"Number out of range: {number}")
            i += 1

            if prev_sign == "+":
                stack.push(number)
            elif prev_sign == "-":
                stack.push(-number)
            elif prev_sign == "*":
                left = stack.pop()
                right = number
                stack.push(left * right)
            elif prev_sign == "/":
                if number == 0:
                    raise ZeroDivisionError("Cannot divide by zero")
                left = stack.pop()
                right = number
                stack.push(left / right)

            # after a number there must be an operator followed by more, or the end
            if i < len(tokens):
                if not self.is_operator(tokens[i]):
                    raise ValueError(f"Expected an operator, got {tokens[i]!r}")
                if i + 1 == len(tokens):
                    raise ValueError("Expression ends with an operator")
                prev_sign = tokens[i]
                i += 1

            # print(stack.data)
        return stack.sum()
