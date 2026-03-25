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
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]


def precedence(operator: str) -> int:
    """
    Return precedence of operators.
    """
    if operator in ('+', '-'):
        return 1
    if operator in ('*', '/'):
        return 2
    return 0


def infix_to_postfix(expression: str) -> str:
    """
    Convert infix expression to postfix using stack.

    Supports operators: +, -, *, /
    Handles parentheses.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()
    output = []

    for char in expression:
        # If operand → add to output
        if char.isalnum():
            output.append(char)

        # If opening bracket → push
        elif char == '(':
            stack.push(char)

        # If closing bracket → pop until '('
        elif char == ')':
            while not stack.is_empty() and stack.peek() != '(':
                output.append(stack.pop())
            stack.pop()  # remove '('

        # If operator
        else:
            while (
                not stack.is_empty() and
                precedence(stack.peek()) >= precedence(char)
            ):
                output.append(stack.pop())
            stack.push(char)

    # Pop remaining operators
    while not stack.is_empty():
        output.append(stack.pop())

    return "".join(output)


def main() -> None:
    """
    Demonstrates infix to postfix conversion.
    """
    expressions = [
        "A+B",
        "A+B*C",
        "(A+B)*C",
        "A+B*(C-D)"
    ]

    for exp in expressions:
        result = infix_to_postfix(exp)
        print(f"{exp} -> {result}")


if __name__ == "__main__":
    main()