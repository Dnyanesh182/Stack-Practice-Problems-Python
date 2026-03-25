class Stack:
    """
    Stack implementation using Python list.

    Provides push, pop, peek, is_empty, and size operations.
    """

    def __init__(self) -> None:
        self.items = []

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def size(self) -> int:
        return len(self.items)

    def push(self, item) -> None:
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            print("Stack Underflow. Cannot pop from empty stack.")
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            print("Stack is empty. No top element.")
            return None
        return self.items[-1]


def reverse_string(input_str: str) -> str:
    """
    Reverse a string using stack.

    Approach:
    - Push all characters to stack
    - Pop them to get reversed order

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()

    # Push all characters onto stack
    for char in input_str:
        stack.push(char)

    reversed_str = ""

    # Pop all characters to form reversed string
    while not stack.is_empty():
        reversed_str += stack.pop()

    return reversed_str


def main() -> None:
    """
    Demonstrates string reversal using stack.
    """
    input_str = "HelloStack"
    result = reverse_string(input_str)

    print(f"Original String: {input_str}")
    print(f"Reversed String: {result}")


if __name__ == "__main__":
    main()