class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()
        islands = 0

        rows, cols = len(grid), len(grid[0])

        def dfs(row, col):
            if (row not in range(rows) or col not in range(cols) or
                (row, col) in visit or grid[row][col] == '0'):
                    return
            visit.add((row, col))

            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == '1' and (row, col) not in visit:
                    islands += 1
                    dfs(row, col)
        return islands