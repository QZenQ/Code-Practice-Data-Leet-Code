class Solution:
    def search(self, nums: list[int], target: int) -> int:
        s = 0
        e = len(nums) - 1

        while(e >= s):
            mid = (e+s)//2

            if(nums[mid] == target): return mid
            elif(nums[mid] > target): e = mid - 1
            else: s = mid + 1

        return -1