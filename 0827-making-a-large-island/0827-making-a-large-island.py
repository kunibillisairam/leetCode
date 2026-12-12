class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        size = {}          # island id -> area
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
        next_id = 2       

        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    stack = [(i, j)]
                    grid[i][j] = next_id
                    area = 0
                    while stack:
                        x, y = stack.pop()
                        area += 1
                        for dx, dy in dirs:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 1:
                                grid[nx][ny] = next_id
                                stack.append((nx, ny))
                    size[next_id] = area
                    next_id += 1

        best = max(size.values(), default=0)  

        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    seen = set()
                    for dx, dy in dirs:
                        nx, ny = i + dx, j + dy
                        if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] > 1:
                            seen.add(grid[nx][ny])
                    best = max(best, 1 + sum(size[s] for s in seen))

        return best