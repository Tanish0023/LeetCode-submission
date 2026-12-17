class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy_min = float("inf")
        max_profit = 0

        for i in prices:
            buy_min = min(buy_min, i)
            max_profit = max(max_profit, i - buy_min)

        return max_profit