class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi=nums[0]
        target=0

        for i in range(len(nums)):
             
            if target<0:
                target=0

            

           
            target+=nums[i]

            maxi=max(maxi,target)
        return(maxi)
        