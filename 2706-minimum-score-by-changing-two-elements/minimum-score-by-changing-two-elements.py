from typing import List

class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)

        # Change two elements to match the other remaining values.
        # The minimum possible score is the smallest range containing
        # the n - 2 unchanged elements.
        return min(
            nums[n - 1] - nums[2],
            nums[n - 2] - nums[1],
            nums[n - 3] - nums[0],
        )