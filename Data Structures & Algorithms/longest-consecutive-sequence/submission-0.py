from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0

        for num in num_set:
            # Only start a sequence if `num` has no predecessor
            if (num - 1) not in num_set:
                current = num
                streak = 1

                while (current + 1) in num_set:
                    current += 1
                    streak += 1

                if streak > best:
                    best = streak

        return best
        