class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        #sort the elements first becuase u cant use a 2 pointers in unordered list
        result=[]
        nums.sort()
        for fixedidx in range(len(nums)-2):
            if fixedidx>0 and nums[fixedidx]==nums[fixedidx-1]:
                continue

            left,right=fixedidx+1,len(nums)-1

            while left<right:
                currtotal=nums[fixedidx]+nums[left]+nums[right]
                if currtotal==0:
                    result.append([nums[fixedidx],nums[left],nums[right]])
                    left+=1
                    right-=1
                
                #elif currtotal<0:
                    while left<right and nums[left]==nums[left-1]:

                        left+=1
                #else:
                    while left <right and nums[right]==nums[right+1]:

                        right-=1
                elif currtotal<0:
                    left+=1
                else:
                    right-=1 

        return result





      

       



        