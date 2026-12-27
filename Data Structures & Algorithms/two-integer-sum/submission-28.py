class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i in range(len(nums)): 
            b = target - nums[i]
            if b in dict : 
                return [dict[b],i]
            dict[nums[i]] = i 