class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        single  = 0
        for num in nums:
            single = single ^ num

        print(single)
        return single