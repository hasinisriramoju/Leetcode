class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row=len(grid)
        col=len(grid[0])
        count=0

        for r in range(row):
            for c in range(col):

                if grid[r][c]=="1":
                    count+=1
                    q=deque([(r,c)])
                    grid[r][c]="0"

                    while q:
                        i,j= q.popleft()

                        if i>0 and grid[i-1][j]=='1':
                            grid[i-1][j]="0"
                            q.append((i-1,j))

                        if i<row-1 and grid[i+1][j]=='1':
                            grid[i+1][j]="0"
                            q.append((i+1,j))


                        if j>0 and grid[i][j-1]=='1':
                            grid[i][j-1]="0"
                            q.append((i,j-1))

                        if j<col-1 and grid[i][j+1]=='1':
                            grid[i][j+1]="0"
                            q.append((i,j+1))

        return count

          

                
        
