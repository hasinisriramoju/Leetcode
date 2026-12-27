class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        def helper(arr):
            memo={}
            def solve(i):
                if i>=len(arr):
                    return 0

                if i in memo:
                    return memo[i]

                take=arr[i]+solve(i+2)
                skip=solve(i+1)
                ans=max(take,skip)
                memo[i]=ans
                return ans
            return solve(0)
            #removing the last number 
        a=helper(nums[:-1])
        #removing the fist oner and we are seeing whih one will give the max one
        b=helper(nums[1:])

        return max(a,b)
        