class Stack:
    """
    Stack implementation using Python list.
    """

    def __init__(self) -> None:
        self.items = []

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def push(self, item) -> None:
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise ValueError("Invalid postfix expression: insufficient operands")
        return self.items.pop()


def evaluate_postfix(expression: str) -> float:
    """
    Evaluate a postfix expression using stack.

    Supports operators: +, -, *, /

    Example: "23*54*+9-" -> ((2*3)+(5*4))-9

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()

    for char in expression:
        # If operand, push as integer
        if char.isdigit():
            stack.push(int(char))

        # If operator, pop two operands
        else:
            operand2 = stack.pop()
            operand1 = stack.pop()

            if char == '+':
                result = operand1 + operand2
            elif char == '-':
                result = operand1 - operand2
            elif char == '*':
                result = operand1 * operand2
            elif char == '/':
                result = operand1 / operand2
            else:
                raise ValueError(f"Unsupported operator: {char}")

            stack.push(result)

    if len(stack.items) != 1:
        raise ValueError("Invalid postfix expression")

    return stack.pop()


def main() -> None:
    """
    Demonstrates postfix expression evaluation.
    """
    expressions = [
        "23*54*+9-",   # (2*3 + 5*4) - 9 = 17
        "82/3-",       # (8/2) - 3 = 1
        "56+7*"        # (5+6)*7 = 77
    ]

    for exp in expressions:
        result = evaluate_postfix(exp)
        print(f"{exp} -> {result}")


if __name__ == "__main__":
    main()