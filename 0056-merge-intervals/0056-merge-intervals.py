class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        

        res=[intervals[0]]

        for i in range(1,len(intervals)):
            curr=intervals[i]
            prev=res[-1]

            if curr[0]<=prev[1]:
                prev[1]=max(curr[1],prev[1])

            else:
                res.append(curr)

        return res

        