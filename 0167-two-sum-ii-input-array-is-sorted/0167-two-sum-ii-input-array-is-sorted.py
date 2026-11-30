class Solution:
    def twoSum(self, s: list[int], target: int) -> list[int]:
        left=0
        right=len(s)-1

        while left<right:
            total=s[left]+s[right]

            if total ==target:
                return [left+1,right+1]
            elif total<target:
                left+=1
            else:
                right-=1

        
        