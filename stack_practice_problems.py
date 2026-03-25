class Stack:
    """
    Stack implementation using Python list.

    Provides push, pop, peek, is_empty, and size operations.
    Ensures clean and maintainable design.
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

    def size(self) -> int:
        """
        Return the number of elements in the stack.

        Time Complexity: O(1)
        """
        return len(self.items)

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

        Handles underflow using is_empty().

        Time Complexity: O(1)
        """
        if self.is_empty():
            print("Stack Underflow. Cannot pop from empty stack.")
            return None

        return self.items.pop()

    def peek(self):
        """
        Return the top element without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            print("Stack is empty. No top element.")
            return None

        return self.items[-1]


def main() -> None:
    """
    Demonstrates stack size functionality.
    """
    stack = Stack()

    print(f"Initial size: {stack.size()}")

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print(f"Size after pushes: {stack.size()}")

    stack.pop()
    print(f"Size after one pop: {stack.size()}")

    stack.pop()
    stack.pop()

    print(f"Final size: {stack.size()}")


if __name__ == "__main__":
    main()