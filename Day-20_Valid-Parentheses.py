# Day 20 - Valid Parentheses
# LeetCode 20 | Easy
#
# Problem:
# Given a string containing only '(', ')', '{', '}', '[' and ']',
# determine if the input string has valid parentheses.
#
# A string is valid when:
# 1. Every opening bracket is closed by the same type of bracket.
# 2. Brackets are closed in the correct order.

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching_brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:
            if char in matching_brackets:
                # A closing bracket must match the latest opening bracket.
                if not stack or stack[-1] != matching_brackets[char]:
                    return False
                stack.pop()
            else:
                # Store opening brackets.
                stack.append(char)

        # No unmatched opening brackets should remain.
        return len(stack) == 0


# Test cases
if __name__ == "__main__":
    solution = Solution()

    print(solution.isValid("()"))       # True
    print(solution.isValid("()[]{}"))   # True
    print(solution.isValid("(]"))       # False
    print(solution.isValid("([])"))     # True
    print(solution.isValid("([)]"))     # False
    print(solution.isValid("{[]}"))     # True


# Example explanation:
# Input: "([])"
# 1. '(' is opening -> push to stack
# 2. '[' is opening -> push to stack
# 3. ']' matches '[' -> pop
# 4. ')' matches '(' -> pop
# Stack is empty, so the string is valid.
#
# Time Complexity: O(n) - each character is processed once.
# Space Complexity: O(n) - in the worst case, all characters are opening brackets.
