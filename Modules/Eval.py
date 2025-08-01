import re

def nyrox_eval(epxr):
    ops = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}

    assoc = {"+": "L", "-": "L", "*": "L", "/": "L", "^": "R"}

    def get_precedence(op):
        return ops[op] if op in ops else 0

    def is_number(token):
        try:
            float(token)
            return True
        except ValueError:
            return False

    def shunting_yard(inputs):
        ops_stack = []
        rpn = []
        token_pattern = r"\d+\.\d+|\d+|[\+\-\*/\^\(\)]"
        tokens = re.findall(token_pattern, inputs)

        for token in tokens:
            if is_number(token):
                rpn.append(token)
            elif token in "+-*/^":
                while (ops_stack and ops_stack[-1] in ops and (
                        (assoc[token] == "L" and get_precedence(ops_stack[-1]) >= get_precedence(token)) or
                        (assoc[token] == "R" and get_precedence(ops_stack[-1]) > get_precedence(token)))):
                    rpn.append(ops_stack.pop())
                ops_stack.append(token)
            elif token == "(":
                ops_stack.append(token)
            elif token == ")":
                while ops_stack and ops_stack[-1] != "(":
                    rpn.append(ops_stack.pop())
                ops_stack.pop()

        while ops_stack:
            rpn.append(ops_stack.pop())

        return rpn

    def evaluate_rpn(rpn_tokens):
        stack = []

        for token in rpn_tokens:
            if is_number(token):
                stack.append(float(token))
            elif token in "+-*/^":
                if len(stack) < 2:
                    return "STACK_ERROR"
                right = stack.pop()
                left = stack.pop()

                if token == "+":
                    stack.append(left + right)
                elif token == "-":
                    stack.append(left - right)
                elif token == "*":
                    stack.append(left * right)
                elif token == "/":
                    stack.append(left / right)
                elif token == "^":
                    stack.append(left ** right)
            else:
                return f"INVALID_TOKEN: {token}"

        return stack[0] if stack else "NO_rpnULT"

    return evaluate_rpn(shunting_yard(epxr))