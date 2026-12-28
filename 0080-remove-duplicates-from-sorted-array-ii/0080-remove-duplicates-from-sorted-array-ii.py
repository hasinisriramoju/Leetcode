class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        left=0
        right=1
        count=1
        while right<len(nums):
            if nums[left]==nums[right]:
                count+=1
            else:
                count=1

            if count<=2:
                left+=1
                nums[left]=nums[right]
            right+=1
        return left+1
        