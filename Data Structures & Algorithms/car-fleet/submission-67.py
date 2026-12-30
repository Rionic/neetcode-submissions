class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1

        pairs = sorted(zip(position, speed))
        fpos, fspd = pairs[-1]
        ftime = (target - fpos) / fspd
        # print(pairs)
        # [(0, 1), (1, 2), (4, 2), (7, 1)], t = target
        for pos, spd in pairs[::-1][1:]:
            # s = [2 1 3 1]
            # If current vehicle collides with the last, form a fleet
            time = (target - pos) / spd
            # print(time, ftime)
            if time > ftime: # time never catches ftime, time becomes new ftime
                ftime = time
                fleets += 1

        return fleets