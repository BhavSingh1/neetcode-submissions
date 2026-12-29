class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # minPrice = prices[0]
        # maxProfit = 0

        # for right in range(len(prices)):
        #     if minPrice > prices[right]:
        #         minPrice = prices[right]

        #     currProfit = prices[right] - minPrice
            
        #     maxProfit = max(maxProfit, currProfit)

        # return maxProfit


        maxProfit, minBuy = 0, prices[0]

        for sell in prices:
            maxProfit = max(maxProfit, sell - minBuy)
            minBuy = min(minBuy, sell)
        return maxProfit