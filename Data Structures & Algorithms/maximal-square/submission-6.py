class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        cache = {}
        max_val = 0

        def dfs(r, c):
            if r >= ROWS or c >= COLS:
                return 0
            
            if (r, c) in cache:
                return cache[(r, c)]
            
            if matrix[r][c] == "0":
                cache[(r, c)] = 0
                return 0


            down = dfs(r + 1, c)
            right = dfs(r, c + 1)
            diag = dfs(r + 1, c + 1)
            cache[(r,c)] = 0
            
            cache[(r,c)] = 1 + min(down,right,diag)
            return cache[(r,c)]
        
        for r in range(ROWS):
            for c in range(COLS):
                max_val = max(max_val, dfs(r, c))
        return max_val ** 2