class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]
        right = 1
        for i in range(1,len(nums)):
            left.append(left[i-1]*nums[i-1])
        for i in range(len(nums)-1,-1,-1):
            right = right*nums[i+1] if i!=len(nums)-1 else 1
            left[i] = left[i]*right
        return left
