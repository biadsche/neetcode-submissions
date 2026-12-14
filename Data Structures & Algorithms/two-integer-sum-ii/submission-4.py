class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        while True:
            dodawanie = numbers[i] + numbers[j]
            if dodawanie > target:
                j-=1
                continue
            if dodawanie < target:
                i+=1
                continue
            return [i+1,j+1]
            
