import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.lower().replace(" ","")
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        for i in range(len(s)//2):
            l = len(s)-i-1
            if s[i] != s[l]:
                return False

        
        return True