class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        res = []

        while l < r:
            sm = numbers[l] + numbers[r]
            if sm == target:
                res.append(l + 1)
                res.append(r + 1)
            if sm < target:
                l += 1
            else:
                r -= 1

        return res