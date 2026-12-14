def storedWater(front : int, end : int, heights: List[int]) ->int:
    minimum = min(heights[front],heights[end])
    length = end - front

    return minimum * length 



class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        i,j = 0, len(heights) -1

        max = 0
        while i < j:
            water = storedWater(i,j,heights)
            if water > max:
                max = water
            if heights[i]>heights[j]:
                j-=1
            else:
                i+=1
        
        return max