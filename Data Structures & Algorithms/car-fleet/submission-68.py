class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1

        pairs = sorted(zip(position, speed))
        ftime = (target - pairs[-1][0]) / pairs[-1][1]
        for pos, spd in pairs[::-1][1:]:
            time = (target - pos) / spd
            if time > ftime:
                ftime = time
                fleets += 1

        return fleets