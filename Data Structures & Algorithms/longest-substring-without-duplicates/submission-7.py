class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        j = 0 
        output = ""
        size = 0 
        for k in range(len(s)):
            while s[k] in output : 
                output = output[1:]
                j+=1
            output = output + s[k]
            
            size = max(size,k-j+1)
        return size