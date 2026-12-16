class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_price = prices[0]
        profit = 0
        for index, sell_price in enumerate(prices):
            buy_price = min(buy_price, prices[index])
            profit = max((sell_price-buy_price), profit)

        return max(profit, 0)
