class Solution:
    def countSubstrings(self, s: str) -> int:
        # Brute force: at each index, run a palindrome check (2 pointer function)
        # What if we are running a palindrome check and are at an index we've already visited?
        # 

        res = 0

        def check(l, r):
            count = 0
            while l > -1 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
            
            return count
            
        for i in range(len(s)):

            # Memoize somehow...?
            res += check(i, i)
            res += check(i, i + 1)
        
        

        return res