class Solution:
    def searchMatrix(self, nums: List[List[int]], target: int) -> bool:
        for row in nums:
            left, right = 0, len(row) - 1
            while left <= right:
                mid = (left + right) // 2
                if row[mid] > target:
                    right = mid - 1
                elif row[mid] < target:
                    left = mid + 1
                else:
                    return True
        return False