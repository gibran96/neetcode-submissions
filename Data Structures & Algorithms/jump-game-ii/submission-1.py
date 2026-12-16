class Solution:
    def jump(self, nums: List[int]) -> int:
        memo = {}
        n = len(nums)

        def dfs(i):
            if i == n - 1:
                return 0
            if nums[i] == 0:
                return 1000000
            if i in memo:
                return memo[i]
            
            end = min(n, i + nums[i] + 1)
            res = 1000000

            for j in range(i + 1, end):
                res = min(res, 1 + dfs(j))
            memo[i] = res
            return res
        return dfs(0)