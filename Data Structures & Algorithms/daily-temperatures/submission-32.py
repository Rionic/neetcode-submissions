class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        s = []
        # s = [(1, 38)(3, 36)(4, 35)]
        #
        for i, t in enumerate(temperatures):

            while s and s[-1][1] < t:
                j, _ = s.pop()
                result[j] = i - j
            
            s.append((i, t))


        return result
