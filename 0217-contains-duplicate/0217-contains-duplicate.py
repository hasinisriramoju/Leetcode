class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        ## set() whenever u see duplicate think of 2 pointer or set 

        if len(nums)==len(set(nums)):
            return False
        else:
            return True
 



        

     


       