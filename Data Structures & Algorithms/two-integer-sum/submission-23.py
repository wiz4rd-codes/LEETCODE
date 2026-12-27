class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for num in nums : 
            dict[num] = dict.get(num,0) + 1
    
        for i in range(len(nums)):
            b = target - nums[i]
            if (b!= nums[i] and dict.get(b,0)>0) or (b==nums[i] and dict.get(b,0)>1):
                return [i, nums.index(b,i+1)]
        return [] 
