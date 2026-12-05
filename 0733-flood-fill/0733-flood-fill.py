class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        row=len(image)
        col=len(image[0])
        q=deque([(sr,sc)])
        ori=image[sr][sc]

        if ori==color:
            return image

        image[sr][sc]=color
         

        

        while q:

            i,j=q.popleft()
            
                 

            if i>0 and image[i-1][j]==ori:
                 
                image[i-1][j]=color


                q.append((i-1,j))

            if i<row-1 and image[i+1][j]==ori:
   
                image[i+1][j]=color
                q.append((i+1,j))
            
            if j>0 and image[i][j-1]==ori:
                 
                image[i][j-1]=color
                q.append((i,j-1))

            if j<col-1 and image[i][j+1]==ori:
                 
                image[i][j+1]=color
                q.append((i,j+1))

        return image

            


        