class Stack:
    """
    Stack implementation using Python list.

    Follows LIFO (Last In First Out) principle.
    Provides basic stack operations: push and pop.
    """

    def __init__(self) -> None:
        # Internal container to store stack elements
        self.items = []

    def push(self, item) -> None:
        """
        Add an element to the top of the stack.

        Time Complexity: O(1)
        """
        self.items.append(item)
        print(f"Pushed: {item}")

    def pop(self):
        """
        Remove and return the top element of the stack.

        Handles underflow condition if stack is empty.

        Time Complexity: O(1)
        """
        if not self.items:
            print("Stack Underflow. Cannot pop from empty stack.")
            return None

        popped = self.items.pop()
        print(f"Popped: {popped}")
        return popped


def main() -> None:
    """
    Entry point for testing stack operations.
    Demonstrates push and pop behavior including edge case.
    """
    stack = Stack()

    # Push elements onto stack
    stack.push(10)
    stack.push(20)
    stack.push(30)

    # Pop elements from stack
    stack.pop()
    stack.pop()
    stack.pop()

    # Edge case: popping from empty stack
    stack.pop()


if __name__ == "__main__":
    main()