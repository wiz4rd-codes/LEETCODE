class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = {}
        output = []
        for num in nums : 
            dict[num] = dict.get(num,0) +1
        l = list(sorted(dict.items(),key= lambda x : x[1] ,reverse = True))
        for i in range(k):
            output.append(l[i][0])
        return output