class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre, post = [0] * len(nums), [0] * len(nums)
        pre[0] = nums[0]
        post[-1] = nums[-1]
        total = nums[0]

        for i in range(1, len(nums)):
            total *= nums[i]
            pre[i] = total
            
        total = nums[-1]
        for i in range(len(nums) -2, -1, -1):
            total *= nums[i]
            post[i] = total

        res = []
        for i in range(len(nums)):
            if i == 0:
                res.append(post[i + 1])
            elif i == len(nums) - 1:
                res.append(pre[i - 1])
            else:
                res.append(pre[i - 1] * post[i + 1])

        return res

