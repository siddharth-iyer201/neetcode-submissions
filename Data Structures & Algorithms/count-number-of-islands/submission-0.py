class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        visit = set()
        islands = 0

        def bfs(row, col):
            q = deque()
            visit.add((row, col))
            q.append((row, col))

            directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
            
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    newRow = r + dr
                    newCol = c + dc
                    if (newRow in range(rows) and
                       newCol in range(cols) and
                       grid[newRow][newCol] == '1' and
                       (newRow, newCol) not in visit):
                       q.append((newRow, newCol))
                       visit.add((newRow, newCol))
        
        rows, cols = len(grid), len(grid[0])

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == '1' and (row, col) not in visit:
                    bfs(row, col)
                    islands += 1
        
        return islands