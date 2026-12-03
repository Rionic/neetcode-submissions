class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curmin = curmax = best = nums[0]


        for num in nums[1:]:
            pos = curmax * num
            neg = curmin * num

            curmax = max(pos, neg, num)
            curmin = min(pos, neg, num)

            best = max(curmax, best)
        return best