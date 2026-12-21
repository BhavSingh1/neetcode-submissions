class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = ''
        
        for letter in s:
            if letter.isalnum():
                newstr += letter.lower()
        return newstr == newstr[::-1]