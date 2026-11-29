class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        directions = [(1, 2), (-1, 2), (2, 1), (-2, 1),
                      (1, -2), (-1, -2), (-2, -1), (2, -1)]
        
        x, y = abs(x), abs(y)
        
        def bfs(r, c):
            q = deque()
            visit = set()
            visit.add((r, c))
            q.append((r, c))
            steps = 0

            while q:
                cur_level = len(q)
                for _ in range(len(q)):
                    tr, tc = q.popleft()
                    if (tr, tc) == (x, y):
                        return steps
                    for dr, dc in directions:
                        nr, nc = tr + dr, tc + dc
                        if (nr >= -2 and nc >= -2) and (nr, nc) not in visit:
                            visit.add((nr, nc))
                            q.append((nr, nc))
                steps += 1

            return steps

        return bfs(0,0)
        

