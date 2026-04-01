class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque([])

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    queue.append((i, j, 0))
        
        while queue:
            row, col, distance = queue.popleft()
            if row > 0 and grid[row - 1][col] == INF:
                grid[row - 1][col] = distance + 1
                queue.append((row - 1, col, distance + 1))
            if row < ROWS - 1 and grid[row + 1][col] == INF:
                grid[row + 1][col] = distance + 1
                queue.append((row + 1, col, distance + 1))
            if col > 0 and grid[row][col - 1] == INF:
                grid[row][col - 1] = distance + 1
                queue.append((row, col - 1, distance + 1))
            if col < COLS - 1 and grid[row][col + 1] == INF:
                grid[row][col + 1] = distance + 1
                queue.append((row, col + 1, distance + 1))
