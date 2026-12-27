class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        Stack = []
        res = [0] * len(temperatures)

        for i,temp in enumerate(temperatures):
            while Stack and temp > Stack[-1][0]:
                res[Stack[-1][1]] = i - Stack[-1][1]
                Stack.pop()

            Stack.append((temp, i))

        print(res)
        return res
