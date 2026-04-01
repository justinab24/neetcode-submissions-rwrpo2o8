class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        q = deque()
        visited = set()
        rows, cols = len(grid), len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    visited.add((i, j))
                    q.append([i, j])
        
        def checkCell(i, j):
            if min(i, j) < 0 or i == rows or j == cols or (i, j) in visited or grid[i][j] == -1:
                return
            visited.add((i, j))
            q.append([i, j])


        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                checkCell(r - 1, c)
                checkCell(r + 1, c)
                checkCell(r, c - 1)
                checkCell(r, c + 1)
            dist += 1
        



            