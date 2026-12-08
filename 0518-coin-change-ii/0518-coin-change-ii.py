class Solution:
    def change(self, amount: int, coins: list[int]) -> int:

        dp=[0]*(amount+1)
        dp[0]=1

        for coin in coins:
            for c in range(coin,amount+1):
                take=dp[c-coin]
                skip=dp[c]
                dp[c]=take+skip

        return dp[amount]
        