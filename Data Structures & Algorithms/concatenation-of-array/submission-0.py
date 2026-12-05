class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2 * n)
        for i in range(0, n, 1):
            ans[i] = nums[i]
            ans[i + n] = nums[i]
        return ans


        