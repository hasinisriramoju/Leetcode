class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        q=deque()
        pending =0
        mini=0
        row=len(grid)
        col=len(grid[0])

        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    q.append((i,j))
                if grid[i][j]==1:
                    pending+=1
                    
        while q and pending>0:
            for i in range(len(q)):

                i,j=q.popleft()

                if i >0 and grid[i-1][j]==1:
                    grid[i-1][j]=2
                    q.append((i-1,j))
                    pending-=1

                if i <row-1 and grid[i+1][j]==1:                    
                    grid[i+1][j]=2
                    q.append((i+1,j))
                    pending-=1

                if j>0 and grid[i][j-1]==1:                    
                    grid[i][j-1]=2
                    q.append((i,j-1))
                    pending-=1
                if j <col-1 and grid[i][j+1]==1:                    
                    grid[i][j+1]=2
                    q.append((i,j+1))
                    pending-=1
            mini+=1


        if pending>0:
            return -1

        return mini


                        







        