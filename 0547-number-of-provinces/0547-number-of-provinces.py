class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        res=[]
        for i in range(len(isConnected)):
            ans=[]
            for j in range(len(isConnected)):
                if isConnected[i][j]==1:
                    ans.append(j)

                     

            res.append(set(ans))

        fi=[]
        for i in range(len(res)):
            rem=[]

            curr= res[i]
            for prev in fi:


                if curr&prev:
                    curr.update(prev)
                else:
                    rem.append(prev)

            rem.append(curr)
            fi=rem

        return len(fi)


        