class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit = set()
        rows, cols = len(grid), len(grid[0])

        def bfs(row, col):
            q = deque()
            q.append((row, col))
            visit.add((row, col))
            area = 1

            directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    newRow = r + dr
                    newCol = c + dc
                    if (newRow in range(rows) and
                        newCol in range(cols) and
                        (newRow, newCol) not in visit and
                        grid[newRow][newCol] == 1):
                            visit.add((newRow, newCol))
                            q.append((newRow, newCol))
                            area += 1
            return area

        maxArea = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (row, col) not in visit:
                    maxArea = max(maxArea, bfs(row, col))
        
        return maxArea

