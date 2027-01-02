# LeetCode 155: Min Stack (Medium)
# Approach: store each value together with the minimum at that point.
# Time: O(1) per operation, Space: O(n)


class MinStack:
    def __init__(self):
        self._stack = []

    def push(self, value: int) -> None:
        if not self._stack:
            current_min = value
        else:
            current_min = min(value, self._stack[-1][1])
        self._stack.append((value, current_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._stack[-1][1]


if __name__ == "__main__":
    values = list(map(int, input("Enter at least two numbers: ").split()))
    stack = MinStack()

    for value in values:
        stack.push(value)

    print("Minimum:", stack.getMin())
    stack.pop()
    print("Top after pop:", stack.top())
    print("Minimum after pop:", stack.getMin())
