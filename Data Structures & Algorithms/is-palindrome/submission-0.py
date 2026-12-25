class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = ""
        for char in s : 
            if char.isalnum() : 
                a = a + char.lower()
        l = 0 
        h = len(a) - 1 
        while l<=h : 
            if(a[l]==a[h]):
                l+=1
                h-=1
            else:
                return False
        return True