
class Solution:
    def moveZeroes(self, nums):
        position = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1


# Test cases
obj = Solution()

nums1 = [0, 1, 0, 3, 12]
obj.moveZeroes(nums1)
print(nums1)

nums2 = [0]
obj.moveZeroes(nums2)
print(nums2)

nums3 = [1, 0, 2, 0, 3]
obj.moveZeroes(nums3)
print(nums3)
