class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        answer=0
        lastseen={}
        left,right=0,0
        while right<len(s):
            if s[right] in lastseen:
                left =max(left,lastseen[s[right]]+1)
            lastseen[s[right]]=right

            current=right-left+1
            answer=max(answer,current)
            right+=1
        return answer





        