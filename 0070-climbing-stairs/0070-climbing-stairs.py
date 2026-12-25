class Solution:
    def climbStairs(self, n: int) -> int:
        memo={}
        def solve(n):


            if n==0:
                return 1
            if n<0:
                return 0

            if n in memo:
                return memo[n]

            a=solve(n-1)
            b=solve(n-2)
            ans=a+b
            memo[n]=ans
            return ans
        return solve(n)
        