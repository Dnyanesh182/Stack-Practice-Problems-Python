class SpecialStack:
    """
    Stack supporting O(1) getMin operation.

    Uses two stacks:
    - main stack → stores all elements
    - min stack → tracks minimum elements
    """

    def __init__(self) -> None:
        self.stack = []
        self.min_stack = []

    def is_empty(self) -> bool:
        return len(self.stack) == 0

    def push(self, value: int) -> None:
        """
        Push element and update min stack.

        Time Complexity: O(1)
        """
        self.stack.append(value)

        # Push to min stack if it's the new minimum
        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

        print(f"Pushed: {value}")

    def pop(self):
        """
        Pop element and update min stack if needed.

        Time Complexity: O(1)
        """
        if self.is_empty():
            print("Stack Underflow")
            return None

        value = self.stack.pop()

        # Sync with min stack
        if value == self.min_stack[-1]:
            self.min_stack.pop()

        print(f"Popped: {value}")
        return value

    def peek(self):
        """
        Return top element.

        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        return self.stack[-1]

    def get_min(self):
        """
        Return minimum element in O(1).

        Time Complexity: O(1)
        """
        if not self.min_stack:
            return None
        return self.min_stack[-1]


def main() -> None:
    """
    Demonstrates Special Stack operations.
    """
    stack = SpecialStack()

    stack.push(10)
    stack.push(5)
    stack.push(20)
    stack.push(3)

    print(f"Current Min: {stack.get_min()}")  # 3

    stack.pop()
    print(f"Current Min after pop: {stack.get_min()}")  # 5

    stack.pop()
    print(f"Current Min after pop: {stack.get_min()}")  # 5


if __name__ == "__main__":
    main()