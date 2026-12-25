class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        memo={}

        def solve(i):
            if i==0:
                return 0
            if i==1:
                return 0
            if i<0:
                return float('inf')
            if i in memo:
                return memo[i]

            a=solve(i-1)+cost[i-1]
            b=float('inf')
            if i>=2:
                b=solve(i-2)+cost[i-2]

            memo[i]=min(a,b)

            return min(a,b)
        return solve(len(cost))

            

   