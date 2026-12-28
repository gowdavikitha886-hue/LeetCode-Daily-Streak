
class Solution:
    def topKFrequent(self, nums, k):
        frequency = {}

        # Count frequency of each number
        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1

        # Sort numbers by frequency
        sorted_nums = sorted(
            frequency,
            key=frequency.get,
            reverse=True
        )

        return sorted_nums[:k]


# Create object
obj = Solution()

print(obj.topKFrequent([1, 1, 1, 2, 2, 3], 2))
print(obj.topKFrequent([1], 1))
print(obj.topKFrequent([4, 4, 4, 5, 5, 6], 2))
