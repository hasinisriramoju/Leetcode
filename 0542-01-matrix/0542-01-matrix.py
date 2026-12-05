class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        row=len(mat)
        col=len(mat[0])
        q=deque()
        for i in range(row):
            for j in range(col):
                if mat[i][j]==0:
                    q.append((i,j))
                else:
                    mat[i][j]=-1

        while q:

            i,j=q.popleft()

            if i>0 and mat[i-1][j]==-1:
                mat[i-1][j]=mat[i][j]+1
                q.append((i-1,j))
            if i<row-1 and mat[i+1][j]==-1:
                mat[i+1][j]=mat[i][j]+1
                q.append((i+1,j))

            if j>0 and mat[i][j-1]==-1:
                mat[i][j-1]=mat[i][j]+1
                q.append((i,j-1))
            if j<col-1 and mat[i][j+1]==-1:
                mat[i][j+1]=mat[i][j]+1
                q.append((i,j+1))

        return mat

        


        