def calculate(expression):
    x, op, z = expression.strip().split()
    a = float(x)
    b = float(z)
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    raise ValueError("Unsupported operator")


def main():
    expr = input("Expression: ")
    print(f"{calculate(expr):.1f}")


if __name__ == "__main__":
    main()
