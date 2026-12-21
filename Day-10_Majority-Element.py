
class Solution:
    def majorityElement(self, nums):
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


# Create object
obj = Solution()

print(obj.majorityElement([3, 2, 3]))
print(obj.majorityElement([2, 2, 1, 1, 1, 2, 2]))
print(obj.majorityElement([1]))
