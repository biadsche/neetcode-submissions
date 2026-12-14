class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_sequence = 0
        for num in nums_set:
            if num - 1 in nums_set:
                continue 
            sequence = 1
            current_num = num
            while True:
                if current_num + 1 not in nums_set:
                    break
                sequence+=1
                current_num +=1
            if sequence >= max_sequence:
                max_sequence = sequence
        return max_sequence