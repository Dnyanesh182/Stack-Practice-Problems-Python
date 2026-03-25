class Stack:
    """
    Stack implementation using Python list.

    Follows LIFO (Last In First Out) principle.
    Supports push, pop, and peek operations.
    """

    def __init__(self) -> None:
        # Internal container for stack elements
        self.items = []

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

        Handles underflow condition.

        Time Complexity: O(1)
        """
        if not self.items:
            print("Stack Underflow. Cannot pop from empty stack.")
            return None

        return self.items.pop()

    def peek(self):
        """
        Return the top element without removing it.

        Handles empty stack safely.

        Time Complexity: O(1)
        """
        if not self.items:
            print("Stack is empty. No top element.")
            return None

        return self.items[-1]


def main() -> None:
    """
    Entry point to demonstrate stack operations including peek.
    """
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print(f"Top element (peek): {stack.peek()}")  # Should be 30

    stack.pop()
    print(f"Top element after pop: {stack.peek()}")  # Should be 20

    # Edge case
    stack.pop()
    stack.pop()
    print(f"Peek on empty stack: {stack.peek()}")


if __name__ == "__main__":
    main()