class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        height = len(matrix)
        width = len(matrix[0])

        array = [matrix[i//width][i%width] for i in range(height*width)]

        l = 0
        r = height*width - 1 

        while l<=r:
            m = (l + r)//2
            if array[m] > target:
                r = m - 1
            elif array[m] < target:
                l = m + 1
            else:
                return True
            
        return False
        