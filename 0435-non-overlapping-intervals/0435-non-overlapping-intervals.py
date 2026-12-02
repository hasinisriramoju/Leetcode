class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        res=[intervals[0]]
        count=0
        for i in range(1,len(intervals)):
            curr=intervals[i]
            prev=res[-1]
            if curr[0]<prev[1]:
                prev[1]=min(prev[1],curr[1])
                count+=1
            else:
                res.append(curr)

        return count
                
            



            
        