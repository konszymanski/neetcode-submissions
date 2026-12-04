import re 

class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        left = 0
        right = len(string) - 1
        #ababa
        while left < right:
            if string[left] == string[right]:
                left += 1
                right -= 1
                continue
            else:
                return False
        return True


