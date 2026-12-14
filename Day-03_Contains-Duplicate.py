
class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False


# Test cases
obj = Solution()

print(obj.containsDuplicate([1, 2, 3, 1]))
print(obj.containsDuplicate([1, 2, 3, 4]))
print(obj.containsDuplicate([1, 1, 1]))
