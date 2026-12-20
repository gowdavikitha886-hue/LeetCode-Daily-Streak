
class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        k = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k


# Test cases
obj = Solution()

nums1 = [1, 1, 2]
k1 = obj.removeDuplicates(nums1)
print("Unique count:", k1)
print("Array:", nums1[:k1])

nums2 = [0, 0, 1, 1, 2, 2, 3]
k2 = obj.removeDuplicates(nums2)
print("Unique count:", k2)
print("Array:", nums2[:k2])
