class Stack:
    """
    Stack implementation using Python list.
    Used here for Next Greater Element problem.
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


def next_greater_elements(arr: list[int]) -> list[int]:
    """
    Find Next Greater Element (NGE) for each element in array.

    NGE = first greater element to the right
    If none → -1

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()
    result = [-1] * len(arr)

    # Traverse from right to left
    for i in range(len(arr) - 1, -1, -1):

        # Remove elements smaller or equal
        while not stack.is_empty() and stack.peek() <= arr[i]:
            stack.pop()

        # Assign result
        result[i] = stack.peek() if not stack.is_empty() else -1

        # Push current element
        stack.push(arr[i])

    return result


def main() -> None:
    """
    Demonstrates Next Greater Element problem.
    """
    arr = [4, 5, 2, 10, 8]

    result = next_greater_elements(arr)

    print(f"Input: {arr}")
    print(f"Next Greater Elements: {result}")


if __name__ == "__main__":
    main()