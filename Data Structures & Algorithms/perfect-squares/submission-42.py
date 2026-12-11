class Solution:
    def numSquares(self, n: int) -> int:
        #@1:28
        # Greedy doesn't work.. 12 would give 9,1,1,1 when 4,4,4 is optimal

        dp = [float('inf')] * (n + 1)
        dp[0] = 0


        for i in range(1, n + 1):
            # Check all ps up to i
            j = 1
            while j**2 <= i:
                dp[i] = min(dp[i], 1 + dp[i - j**2])
                j += 1

        return dp[n]