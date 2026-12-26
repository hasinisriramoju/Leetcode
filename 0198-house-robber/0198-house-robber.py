
class Solution:
    def rob(self, nums: list[int]) -> int:
        memo={}
        def solve(i):
            if i>=len(nums):
                return 0

            if i in memo:
                return memo[i]

            take=nums[i]+solve(i+2)
            skip=solve(i+1)
            ans=max(take,skip)
            memo[i]=ans
            return ans
        return solve(0)
         