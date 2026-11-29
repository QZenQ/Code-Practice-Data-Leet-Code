class Solution:
    def maxArea(self, heights: list[int]) -> int:
        fp = 0
        lp = len(heights) - 1

        maxArea = 0

        while lp > fp:
            maxArea = max(maxArea, min(heights[fp], heights[lp]) * (lp - fp))
             
            if(heights[lp] > heights[fp]):
                fp +=1
            else:
                lp -=1

        return maxArea