class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        buy_price = prices[0]
        max_profit=0
        for price in prices:
            if (buy_price>price):
                buy_price = price
                
            else:
                profit = price-buy_price
                max_profit= max(profit,max_profit)
        return max_profit

        