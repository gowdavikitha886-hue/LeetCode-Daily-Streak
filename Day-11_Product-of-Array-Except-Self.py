
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)

        result = [1] * n

        # Calculate left products
        left = 1
        for i in range(n):
            result[i] = left
            left *= nums[i]

        # Calculate right products
        right = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right
            right *= nums[i]

        return result


# Create object
obj = Solution()

print(obj.productExceptSelf([1, 2, 3, 4]))
print(obj.productExceptSelf([-1, 1, 0, -3, 3]))
print(obj.productExceptSelf([2, 3, 4, 5]))
