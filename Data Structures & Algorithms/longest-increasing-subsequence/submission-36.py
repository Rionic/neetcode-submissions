class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        # LIS[0] = choose/ignore cur num + LIS[1]
        LIS = [1] * len(nums)
        # [9,1,4,2,3,3,7]   
        # [0,0,0,0,0,2,1]   
        #                   
        for i in range(len(nums) -2, -1, -1):
                                
            for j in range(i + 1, len(nums)):
                # LIS[i] = LIS[j]
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])
                

        print(LIS)
        return max(LIS)
