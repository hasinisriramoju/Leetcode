class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total=sum(nums)
        if abs(target)>total or (total+target)%2!=0:
            return 0
        target=(total+target)//2

        dp=[0]*(target+1)
        dp[0]=1

        for num in nums:
            for c in range(target,num-1,-1):
                take=dp[c-num]
                skip=dp[c]

                dp[c]=take+skip

        return dp[target]

        