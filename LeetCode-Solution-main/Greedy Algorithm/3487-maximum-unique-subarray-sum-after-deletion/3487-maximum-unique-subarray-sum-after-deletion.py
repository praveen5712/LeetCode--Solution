class Solution:
    def maxSum(self, nums: List[int]) -> int:
        positive = set(x for x in nums if x > 0)

        if positive:
            return sum(positive)

        return max(nums)