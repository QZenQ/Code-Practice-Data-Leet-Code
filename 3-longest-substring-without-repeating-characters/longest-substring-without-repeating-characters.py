class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if(len(s) == 0):
            return 0
        rd = {}
        maxLen = 0
        lp = 0
        for i in range(len(s)):

            if s[i] in rd:
                if(lp < rd[s[i]] + 1):
                    lp = rd[s[i]] + 1   
                             
                
            rd[s[i]] = i
             
            if(maxLen < i - lp):
                 
                maxLen = max(maxLen, i - lp)
             
            
            
        
        print(maxLen)
 
        return maxLen + 1
        