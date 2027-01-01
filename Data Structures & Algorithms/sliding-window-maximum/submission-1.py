class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        x = []
        q = []  # plain list of indices (no modules)
        left = 0
        right = 0

        while left <= len(nums) - k:
            while right < left + k:
                while q and nums[q[-1]] <= nums[right]:
                    q.pop()
                q.append(right)
                right += 1

            if q[0] < left:
                q.pop(0)

            x.append(nums[q[0]])
            left += 1

        return x