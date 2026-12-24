class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        


        for row in matrix:
            r = len(row)-1
            if row[r] < target:
                continue
            
            l = 0
            
            while l <= r:
                m = l + (r -l) // 2

                if row[m] == target:
                    return True
                elif row[m] > target:
                    r = m-1
                else:
                    l = m+1

        return False