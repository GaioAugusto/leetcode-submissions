class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Buy stock, keep for as long as the stock keep rising.
        # If it fell, sell at the max point
        # Buy when it reaches the lowest point, as long as you can sell for more later on
        buy = 0
        profit = 0
        for i in range(1, len(prices)):
            # Find the buy point
            if prices[i] < prices[i-1]: # Found sell point (i-1)
                profit += prices[i-1] - prices[buy]
                buy = i

        profit += prices[-1] - prices[buy]
        return profit