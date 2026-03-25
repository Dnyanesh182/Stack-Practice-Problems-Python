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


def is_balanced(expression: str) -> bool:
    """
    Check if parentheses are balanced using stack.

    Supports: (), {}, []

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()

    # Mapping closing brackets to opening brackets
    matching_pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in expression:
        # If opening bracket, push to stack
        if char in matching_pairs.values():
            stack.push(char)

        # If closing bracket
        elif char in matching_pairs:
            if stack.is_empty():
                return False

            top = stack.pop()

            # Check if matching
            if top != matching_pairs[char]:
                return False

    # If stack is empty → balanced
    return stack.is_empty()


def main() -> None:
    """
    Demonstrates balanced parentheses validation.
    """
    expressions = [
        "{[()]}",
        "{[(])}",
        "((()))",
        "({[)]}",
        ""
    ]

    for exp in expressions:
        result = is_balanced(exp)
        print(f"{exp} -> {'Balanced' if result else 'Not Balanced'}")


if __name__ == "__main__":
    main()