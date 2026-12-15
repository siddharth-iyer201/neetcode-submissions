class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time, fresh = 0, 0
        q = deque()
        rows, cols = len(grid), len(grid[0])

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    q.append([row, col])
        
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    newRow, newCol = r + dr, c + dc
                    if (newRow in range(rows) and
                        newCol in range(cols) and
                        grid[newRow][newCol] == 1):
                        grid[newRow][newCol] = 2
                        fresh -= 1
                        q.append([newRow, newCol])
            time += 1
    
        return time if fresh == 0 else -1