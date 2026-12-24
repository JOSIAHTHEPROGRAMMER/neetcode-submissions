class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        


        M, N = len(matrix), len(matrix[0])

            
        l = 0
        r = M * N - 1
            
        while l <= r:
            m = l + (r -l) // 2
            row, col = m // N, m % N
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                    r = m-1
            else:
                    l = m+1

        return False