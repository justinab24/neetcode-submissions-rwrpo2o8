class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        visit = set()
        
        def checkCell(i, j):
            if min(i, j) < 0 or i == rows or j == cols or (i,j) in visit or grid[i][j] == -1:
                return
            visit.add((i,j))
            q.append([i, j])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append([i, j])
                    visit.add((i, j))
        
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                checkCell(r - 1, c)
                checkCell(r + 1, c)
                checkCell(r, c + 1)
                checkCell(r, c - 1)
            dist += 1

        
            