class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        dp = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]

            profit = 0

            if buying:
                profit = max(dfs(i + 1, buying), dfs(i + 1, not buying) - prices[i])
            else:
                profit = max(dfs(i + 1, buying), dfs(i + 2, not buying) + prices[i])

            dp[(i, buying)] = profit
            return profit

        return dfs(0, True)
