class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        l = 0
        h = (len(matrix) * len(matrix[0])) - 1

        # print(len(matrix))
        # print(len(matrix[0]))
        # print()
        while h >= l:
            
            
            mid = (l + h)//2

            # print(mid)
            print((mid // len(matrix)))            
            print(mid % len(matrix[0]))
            
           
            middle = matrix[(mid // (len(matrix[0])))][mid % (len(matrix[0]))]
            
            print(middle)
             
            if middle == target:
                return True
            elif  target < middle:
                h = mid - 1
            else:
                l = mid + 1

            print()
            
        return False