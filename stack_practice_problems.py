class Stack:
    """
    Stack implementation using Python list.

    Provides push, pop, peek, and is_empty operations.
    Handles underflow conditions safely.
    """

    def __init__(self) -> None:
        # Internal storage for stack elements
        self.items = []

    def is_empty(self) -> bool:
        """
        Check whether the stack is empty.

        Time Complexity: O(1)
        """
        return len(self.items) == 0

    def push(self, item) -> None:
        """
        Push an element onto the stack.

        Time Complexity: O(1)
        """
        self.items.append(item)
        print(f"Pushed: {item}")

    def pop(self):
        """
        Remove and return the top element of the stack.

        Uses is_empty() to handle underflow.

        Time Complexity: O(1)
        """
        if self.is_empty():
            print("Stack Underflow. Cannot pop from empty stack.")
            return None

        return self.items.pop()

    def peek(self):
        """
        Return the top element without removing it.

        Uses is_empty() for safety.

        Time Complexity: O(1)
        """
        if self.is_empty():
            print("Stack is empty. No top element.")
            return None

        return self.items[-1]


def main() -> None:
    """
    Demonstrates stack operations with proper empty checks.
    """
    stack = Stack()

    print(f"Is stack empty? {stack.is_empty()}")

    stack.push(10)
    stack.push(20)

    print(f"Top element: {stack.peek()}")

    stack.pop()
    stack.pop()

    # Underflow cases
    stack.pop()
    stack.peek()

    print(f"Is stack empty? {stack.is_empty()}")


if __name__ == "__main__":
    main()