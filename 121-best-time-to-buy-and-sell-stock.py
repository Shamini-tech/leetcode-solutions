# LeetCode 121: Best Time to Buy and Sell Stock
# Approach: track the lowest price so far and the best profit from selling today.
# Time: O(n), Space: O(1)


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit


if __name__ == "__main__":
    prices = list(map(int, input("Enter prices separated by spaces: ").split()))
    print(Solution().maxProfit(prices))
