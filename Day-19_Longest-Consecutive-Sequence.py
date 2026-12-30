
class Solution:
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest = 0

        for num in num_set:

            # Start only from the beginning of a sequence
            if num - 1 not in num_set:
                current_num = num
                count = 1

                # Find consecutive numbers
                while current_num + 1 in num_set:
                    current_num += 1
                    count += 1

                longest = max(longest, count)

        return longest


# Create object
obj = Solution()

print(obj.longestConsecutive([100, 4, 200, 1, 3, 2]))
print(obj.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))
print(obj.longestConsecutive([1, 0, 1, 2]))
