class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        counter = set()

        for num in nums:
            if(num in counter):
                return True
            
            counter.add(num)

        return False