class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        total=0
        for i in range(k):
            if s[i] in "aeiou":

                total+=1

            left=0
            maxp=total

        for right in range(k,len(s)):
            if s[right] in "aeiou":
                total+=1
            if s[left] in "aeiou":
                total-=1
            left+=1
                
            maxp=max(maxp,total)
        return maxp

        