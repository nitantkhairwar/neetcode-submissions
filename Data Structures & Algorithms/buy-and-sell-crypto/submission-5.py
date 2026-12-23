class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        bp = float("inf")
        for i in range(1,len(prices)):
            bp = min(bp, prices[i-1])
            max_profit = max(max_profit, prices[i]-bp)
        return max_profit
