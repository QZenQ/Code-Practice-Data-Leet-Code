class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleet = []
        info = []

        for i in range(len(position)):
            info.append((position[i], speed[i]))

        info.sort(reverse = True)
        
        for i in range(len(info)):
            t = (target - info[i][0]) / info[i][1]
            if fleet:
                

                if t > fleet[-1]:
                    fleet.append(t)
            else:
                fleet.append(t)

        return len(fleet)