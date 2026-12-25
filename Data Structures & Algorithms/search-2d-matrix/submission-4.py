class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0 
        h = len(matrix) - 1
        while l<= h:
            m = (l+h)//2
            if (matrix[m][0]<=target and matrix[m][len(matrix[m])-1]>=target):
                low = 0
                high = len(matrix[m])-1
                while low<=high:
                    mid = (low+high)//2
                    if matrix[m][mid] == target : 
                        return True 
                    elif matrix[m][mid]<target:
                        low = mid+1
                    else : 
                        high = mid - 1
                return False
            elif(matrix[m][0]>target):
                h = m -1 
            else : 
                l = m+1
        return False