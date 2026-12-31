class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        val = 0
        for num in digits:
            val *= 10
            val += num
            

        val += 1

        digits.clear()

        while val > 0:
            val, res = divmod(val, 10)          
            digits.append(res)

        digits.reverse()

        return digits