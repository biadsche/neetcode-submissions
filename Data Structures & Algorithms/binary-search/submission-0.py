def middle(nums: List[int]) -> int:
    l = len(nums)
    if l % 2 == 0:
        middle = (nums[l//2-1] + nums[l//2]) /2
    else:
        middle = nums[l//2]
    return int(middle)
    

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid -1
        return -1
        
        

            

