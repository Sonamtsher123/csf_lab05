def check_balance(expr):
    stack = []

    for ch in expr:
        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)
        elif ch == ')' or ch == '}' or ch == ']':
            if len(stack) == 0:
                return "Not Balanced"

            top = stack.pop()

            if ch == ')' and top != '(':
                return "Not Balanced"
            if ch == '}' and top != '{':
                return "Not Balanced"
            if ch == ']' and top != '[':
                return "Not Balanced"
    if len(stack) == 0:
        return "Balanced"
    else:
        return "Not Balanced"
exp1 = "(a+b)*(c+d)"
exp2 = "(a+b)*(c+d"

print("Input:", exp1)
print("Output:", check_balance(exp1))

print("Input:", exp2)
print("Output:", check_balance(exp2))
