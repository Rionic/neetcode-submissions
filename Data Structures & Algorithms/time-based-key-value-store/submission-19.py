class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:

        nums = self.hashmap[key]
        l, r = 0, len(nums) - 1
        cand = (-1, '')
        while l <= r:
            m = (r + l)//2
            # print(nums[m], timestamp)

            if nums[m][0] == timestamp:
                return nums[m][1]
            elif nums[m][0] > timestamp:
                r = m - 1
            else:
                if nums[m][0] > cand[0]:
                    # print('set')
                    cand = nums[m]
                l = m + 1
        # print(cand)
        return cand[1]

