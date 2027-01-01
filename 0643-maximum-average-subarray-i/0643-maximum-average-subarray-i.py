class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        ans=0
        total=0
        for i in range(k):
            ans+=nums[i]
            total=ans/k

        maxpar=total
        left=0

        for right in range(k,len(nums)):
            ans+=nums[right]
            ans-=nums[left]
            left+=1
            total=ans/k

            maxpar=max(maxpar,total)

        return maxpar

       