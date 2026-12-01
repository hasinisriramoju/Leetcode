class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        slow =0
        for fast in range(len(nums)):
            if nums[fast]!=0:
                nums[slow],nums[fast]=nums[fast],nums[slow]
                slow+=1
            
        return slow+1
        """
        Do not return anything, modify nums in-place instead.
        """
        