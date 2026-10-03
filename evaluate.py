from stack import Stack

class Evaluate(): 
    def is_operator(self, op):
        if op == "+" or op == "-" or op == "*" or op == "/":
            return True
        return False

    def normalize_str(self, exp): 
        return exp.replace(" ", "")

    def solve_exp(self, str_exp):
        stack = Stack()
        exp = self.normalize_str(str_exp)
        num_str = ""
        prev_sign = "+"

        for ch in exp + "+":
            if ch.isdigit():
                num_str += ch
            elif num_str == "" and ch in "+-":
                num_str = ch
                continue
            elif self.is_operator(ch):
                number = int(num_str)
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

                num_str = ""
                prev_sign = ch

            # print(stack.data)
        return stack.sum()