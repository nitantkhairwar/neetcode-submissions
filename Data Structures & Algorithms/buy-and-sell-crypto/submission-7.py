class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        mbuy = float("inf")
        for i in range(1, len(prices)):
            mbuy = min(mbuy, prices[i-1])
            maxprofit = max(maxprofit, prices[i]-mbuy)
        return maxprofit