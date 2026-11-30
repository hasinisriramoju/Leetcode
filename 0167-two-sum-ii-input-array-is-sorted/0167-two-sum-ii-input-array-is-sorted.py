class Solution:
    def twoSum(self, s: list[int], target: int) -> list[int]:

        left =0
        right=len(s)-1

        while left<right:
            ans=s[left]+s[right]

            
            if ans==target:
                return[left+1,right+1]
            elif ans<target:
                left+=1
            else:
                right-=1

    
         
        