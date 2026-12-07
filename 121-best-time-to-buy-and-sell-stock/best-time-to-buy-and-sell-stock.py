class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy = 0
        for i in range(len(prices)):
            if prices[i] <= prices[buy]:
                buy = i
            else:
                if prices[i] - prices[buy] > max_profit:
                    max_profit = prices[i] - prices[buy]
        
        return max_profit