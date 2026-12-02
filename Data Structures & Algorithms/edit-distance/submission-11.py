class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # 9:34pm start
        # 3 ops at each pt
        # dp[i][j] = min ops to match last i chars of w1
        # with last j chars of w2
        # word1 x word2 matrix
        n = len(word1)
        m = len(word2)
        dp = [[float('inf')] * (m + 1) for i in range(n + 1)]

        for i in range(n + 1):
            dp[i][-1] = n - i
        for j in range(m + 1):
            dp[-1][j] = m - j

        for i in range(n - 1, -1, -1):
            # We assume to transform w2 into w1
            for j in range(m - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                    continue
                insert = 1 + dp[i][j + 1]
                delete = 1 + dp[i + 1][j]
                replace = 1 + dp[i + 1][j + 1]
                dp[i][j] = min(insert, delete, replace)

        return dp[0][0]
