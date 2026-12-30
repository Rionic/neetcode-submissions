class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # 7:42
        n = len(s)

        dp = [0] * (n + 1)
        dp[0] = 1

        for i in range(1, n + 1):

            for word in wordDict:
                m = len(word)
                if m > i:
                    continue
                if word == s[i - m:i]:
                    dp[i] = max(dp[i], dp[i - m])
                if dp[i] == 1:
                    break

        return dp[n] == 1            