class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        directions = [(1,2), (-1,2), (1, -2), (-1,-2),
                      (2,1), (-2,1), (2,-1), (-2,-1)]
        moves = 0
        x, y = abs(x), abs(y)
        def bfs(r,c):
            q = collections.deque()
            visit = set()
            q.append((r,c))
            visit.add((r,c))
            steps = 0
            while q:
                for _ in range(len(q)):
                    tr, tc = q.popleft()
                    if (tr,tc) == (x,y):
                        return steps
                    for dr, dc in directions:
                        nr, nc = tr + dr, tc + dc
                        if (nr, nc) not in visit and (nr >= -2 and nc >= -2): 
                            q.append((nr,nc))
                            visit.add((nr,nc))
                steps += 1
            return steps
        return bfs(0,0)