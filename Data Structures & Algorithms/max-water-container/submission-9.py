class Solution:
    def maxArea(self, heights: List[int]) -> int:
        j = 0
        k = len(heights)-1
        output = 0
        while j <k : 
            if (k-j)*min(heights[j],heights[k]) > output : 
                output = (k-j)*min(heights[j],heights[k])
            if heights[j]<=heights[k]:
                j+=1
            elif heights[j]>heights[k]:
                k-=1
        return output