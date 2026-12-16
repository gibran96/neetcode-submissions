import collections
class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        directions = [(0,1), (0, -1), (1,0), (-1,0)]
        islands = 0

        def bfs(r, c):
            q = collections.deque()
            q.append((r,c))
            visit.add((r,c))
            is_closed = True

            while q:
                tr, tc = q.popleft()
                for dr, dc in directions:
                    nr, nc = tr + dr, tc + dc
                    if (min(nr, nc) < 0 or 
                        nr >= ROWS or nc >= COLS):
                        is_closed = False
                        continue

                    if grid[nr][nc] == 0 and (nr,nc) not in visit:    
                        q.append((nr,nc))
                        visit.add((nr, nc))
            return 1 if is_closed else 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0 and (r,c) not in visit:
                    islands += bfs(r,c)

        return islands