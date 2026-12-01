class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        buy = 0
        buy2 = 0
        sell = 0
        for i in range(len(prices) -1, -1, -1):

            new_buy = max(buy, sell - prices[i])
            new_sell = max(sell, buy2 + prices[i])

            buy2 = buy
            buy = new_buy
            sell = new_sell

        return buy

        # dp = {}

        # def dfs(i, buying):
        #     if i >= len(prices):
        #         return 0
            
        #     if (i, buying) in dp:
        #         return dp[(i, buying)]

        #     profit = 0

        #     if buying:
        #         profit = max(dfs(i + 1, buying), dfs(i + 1, not buying) - prices[i])
        #     else:
        #         profit = max(dfs(i + 1, buying), dfs(i + 2, not buying) + prices[i])

        #     dp[(i, buying)] = profit
        #     return profit

        # return dfs(0, True)
