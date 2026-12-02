class Solution:
    def canJump(self, nums: list[int]) -> bool:
        fur=0

        for i in range(len(nums)):
            if i > fur:
                return False

            fur=max(fur,nums[i]+i)

        return True
        