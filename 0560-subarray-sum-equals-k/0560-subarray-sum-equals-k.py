class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen={0:1}
        count=0
        total=0

        for i in range(len(nums)):
            total+=nums[i]
            req=total-k
            if req in seen:
                count+=seen[req]
            if total in seen:
                seen[total]+=1
            else:
                seen[total]=1
        return count
        
         