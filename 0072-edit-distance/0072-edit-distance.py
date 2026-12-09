class Solution:


    def minDistance(self, word1: str, word2: str) -> int:

        m=len(word1)
        n=len(word2)

        dp=[]
        for _ in range(m+1):
            row=[0]*(n+1)
            dp.append(row)

        for i in range(1,m+1):
            dp[i][0]=i

        for j in range(1,n+1):
            dp[0][j]=j

        for i in range(1,m+1):
            for j in range(1,n+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j]=dp[i-1][j-1]
                else:
                    insert=dp[i-1][j]
                    delete=dp[i][j-1]
                    update=dp[i-1][j-1]

                    dp[i][j]=1+ min(insert,delete,update)

        return dp[m][n]


        