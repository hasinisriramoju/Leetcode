class Solution:
    def canPartition(self, nums: list[int]) -> bool:


        total=sum(nums)
        if total%2!=0:
            return False
        target=total//2

        dp=[False]*(target+1)
        dp[0]=True
        for num in nums:
            for c in range(target,num-1,-1):
                take=dp[c-num]
                skip=dp[c]
                
                dp[c]=take or skip

        return dp[target]


         