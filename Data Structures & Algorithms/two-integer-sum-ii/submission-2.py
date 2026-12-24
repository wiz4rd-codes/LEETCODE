class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        a = 1
        b = len(numbers)
        while a<b:
            sum = numbers[a-1]+numbers[b-1] 
            if sum == target:
                return [a,b]
            elif sum< target:
                a +=1
            else: 
                b-=1
        return []
