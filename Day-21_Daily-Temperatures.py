# Day 21 - Daily Temperatures
# LeetCode 739 | Medium
#
# Problem:
# For each day, find how many days you must wait until a warmer temperature.
# If no warmer future day exists, return 0 for that day.

class Solution:
    def dailyTemperatures(self, temperatures):
        answer = [0] * len(temperatures)
        stack = []  # Stores indexes of days waiting for a warmer day.

        for i, temperature in enumerate(temperatures):
            # Today's temperature may be warmer than previous days.
            while stack and temperature > temperatures[stack[-1]]:
                previous_day = stack.pop()
                answer[previous_day] = i - previous_day

            stack.append(i)

        return answer


# Test cases
if __name__ == "__main__":
    solution = Solution()

    print(solution.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))
    # Expected: [1, 1, 4, 2, 1, 1, 0, 0]

    print(solution.dailyTemperatures([30, 40, 50, 60]))
    # Expected: [1, 1, 1, 0]

    print(solution.dailyTemperatures([30, 60, 90]))
    # Expected: [1, 1, 0]

    print(solution.dailyTemperatures([90, 80, 70]))
    # Expected: [0, 0, 0]


# Simple explanation:
# 1. Create an answer array filled with zeros.
# 2. Use a stack to store indexes of days waiting for warmer temperatures.
# 3. When today's temperature is warmer than the temperature at the top
#    index, pop that index and calculate the number of days waited.
# 4. Push today's index onto the stack.
#
# Time Complexity: O(n) - each index is pushed and popped at most once.
# Space Complexity: O(n) - answer array and stack.
