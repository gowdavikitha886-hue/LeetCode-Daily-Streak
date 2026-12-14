
class Solution:
    def maxProfit(self, prices):
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit


# Test cases
obj = Solution()

print(obj.maxProfit([7, 1, 5, 3, 6, 4]))
print(obj.maxProfit([7, 6, 4, 3, 1]))
print(obj.maxProfit([2, 4, 1]))
