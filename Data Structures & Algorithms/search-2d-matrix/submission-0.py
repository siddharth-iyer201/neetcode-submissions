class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        for i in range(rows):
            row = matrix[i]
            low, high = 0, len(row) - 1
            if row[low] <= target <= row[high]:
                while low <= high:
                    mid = (low + high) // 2
                    if row[mid] < target:
                        low = mid + 1
                    elif row[mid] > target:
                        high = mid - 1
                    else:
                        return row[mid] == target
        return False