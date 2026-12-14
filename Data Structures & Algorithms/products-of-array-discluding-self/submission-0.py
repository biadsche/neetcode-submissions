import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        for i, num in enumerate(nums):
            rest = nums[:i] + nums[i+1:]
            iloczyn_pozostalych = math.prod(rest)
            output.append(iloczyn_pozostalych)
        
        return output