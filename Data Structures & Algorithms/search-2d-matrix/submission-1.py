class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        bottom, top = 0, rows - 1
        while bottom <= top:
            midRow = (bottom + top) // 2
            row = matrix[midRow]
            low, high = 0, len(row) - 1
            if row[low] <= target <= row[high]:
                while low <= high:
                    mid = (low + high) // 2
                    if row[mid] < target:
                        low = mid + 1
                    elif row[mid] > target:
                        high = mid - 1
                    else:
                        return True
                return False
            elif row[low] > target:
                top = midRow - 1
            else:
                bottom = midRow + 1
        return False