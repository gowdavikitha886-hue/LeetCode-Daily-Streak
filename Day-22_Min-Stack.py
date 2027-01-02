# Day 22 - Min Stack
# LeetCode 155 | Medium
#
# Design a stack that supports push, pop, top, and retrieving the minimum
# element. Each operation must take O(1) time.

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack:
            value = self.stack.pop()
            if value == self.min_stack[-1]:
                self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    min_stack = MinStack()

    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    print("Minimum:", min_stack.getMin())  # -3

    min_stack.pop()
    print("Top:", min_stack.top())         # 0
    print("Minimum:", min_stack.getMin())  # -2

    min_stack.push(-5)
    print("Minimum:", min_stack.getMin())  # -5

    min_stack.pop()
    print("Minimum:", min_stack.getMin())  # -2


# Explanation:
# - stack stores all pushed values.
# - min_stack stores the current minimum values.
# - Push to min_stack when the new value is <= the current minimum.
# - When popping the current minimum, pop it from min_stack too.
# - The top of min_stack is always the minimum.
#
# Time Complexity: O(1) for push, pop, top, and getMin.
# Space Complexity: O(n).
