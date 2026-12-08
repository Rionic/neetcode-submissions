class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre, post, res = [0] * n, [0] * n, [0] * n
        pre[0] = nums[0]
        post[-1] = nums[-1]
        total = nums[0]

        for i in range(1, n):
            total *= nums[i]
            pre[i] = total

        total = nums[-1]
        for i in range(n -2, -1, -1):
            total *= nums[i]
            post[i] = total

        res[0] = post[1]
        res[-1] = pre[-2]
        for i in range(1, n - 1):
            res[i] = pre[i - 1] * post[i + 1]

        return res

