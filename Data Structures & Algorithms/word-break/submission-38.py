class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # 9:16
        dp = [False for _ in range(len(s) + 1)]
        dp[0] = True

        for i in range(1, len(s) + 1):

            for word in wordDict:
                n = len(word)

                if n <= i: # If this word even fits our string
                    if word == s[i - n:i] and dp[i - n]: # If the word matches last chunk of string & the part before it is valid
                        dp[i] = True # s[:i] is valid
                        break
        return dp[-1]