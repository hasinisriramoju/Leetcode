class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left=0
        right =0
        maxpro=0

        while right<len(prices):
            if prices[left]>prices[right]:
                left=right
            else:
                profit=prices[right]-prices[left]
                maxpro=max(maxpro,profit)
            right+=1
        return maxpro




         






        


        