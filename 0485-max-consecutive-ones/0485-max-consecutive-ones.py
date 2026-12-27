class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        
        count=0
        maxcount=0
        for right in range(len(nums)):
            if nums[right]==1:
                count+=1
                maxcount=max(maxcount,count)
            else:
                count=0
         
 
        return maxcount


        