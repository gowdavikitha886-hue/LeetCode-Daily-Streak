
class Solution:
    def maxProduct(self, nums):
        max_product = nums[0]
        min_product = nums[0]
        result = nums[0]

        for num in nums[1:]:

            # Negative number swaps maximum and minimum
            if num < 0:
                max_product, min_product = min_product, max_product

            max_product = max(num, max_product * num)
            min_product = min(num, min_product * num)

            result = max(result, max_product)

        return result


# Create object
obj = Solution()

print(obj.maxProduct([2, 3, -2, 4]))
print(obj.maxProduct([-2, 0, -1]))
print(obj.maxProduct([-2, 3, -4]))
