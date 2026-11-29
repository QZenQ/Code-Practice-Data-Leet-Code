class Solution:
    def topKFrequent(self, nums: list[int], n: int) -> list[int]:
        counter = {}

        for num in nums:
            counter[num] = counter.get(num, 0) + 1
       
        freqH = [[] for _ in range(len(nums))]
        
        for k in counter:
            
            freqH[counter[k] -1].append(k)

      
        result = []
        print(freqH)

        for i in range(len(freqH) - 1, -1, -1):
            for val in freqH[i]:
                
                result.append(val)

                print(len(result))
                print(k)

                print()


                if(len(result) == n):
                    print("enter")
                    return result
                
                


        print(result)
        