class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left, right = 0, len(heights) - 1
        best = 0

        while left < right:
            width = right - left
            current_height = min(heights[left], heights[right])
            best = max(best, width * current_height)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return best