class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean=""

        for ch in s:
            if ch.isalnum():
                clean+=ch.lower()

        if clean[::-1]==clean:
            return True
        else:
            return False



        

        

         
         
        

         
        
         


       
         
        