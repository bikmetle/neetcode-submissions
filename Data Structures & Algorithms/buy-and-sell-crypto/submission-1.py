class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_price = prices[0]
        profit = 0
        for sell_price in prices:
            buy_price = min(buy_price, sell_price)
            profit = max((sell_price-buy_price), profit)

        return max(profit, 0)
