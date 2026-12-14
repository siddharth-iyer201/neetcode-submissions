class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit = set()
        rows, cols = len(grid), len(grid[0])

        def dfs(row, col):
            if (row not in range(rows) or col not in range(cols) or
                (row, col) in visit or grid[row][col] == 0):
                    return 0
            
            visit.add((row, col))

            return (1 + dfs(row + 1, col) +
                       dfs(row - 1, col) +
                       dfs(row, col + 1) +
                       dfs(row, col - 1))
        
        area = 0
        for row in range(rows):
            for col in range(cols):
                area = max(area, dfs(row, col))
        
        return area