class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0

        maxSum = 0

        for sell in range(len(prices)):
            if prices[sell] < prices[buy]:
                buy = sell

            profit = prices[sell] - prices[buy]

            maxSum = max(profit, maxSum)


        return maxSum 
            
