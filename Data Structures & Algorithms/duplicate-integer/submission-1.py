class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = set()
        for i in range(len(nums)):
            b = len(a)
            a.add(nums[i])
            if len(a)==b : 
                return True
        return False