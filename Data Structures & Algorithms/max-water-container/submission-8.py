class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        i = 0
        j = len(heights) - 1
        while i < len(heights) and j >= 0:
            area = min(heights[i], heights[j]) * (j-i)
            if area > maxArea:
                maxArea = area
            elif heights[i] < heights[j]:
                i += 1
            else:
                j -= 1

        return maxArea


        