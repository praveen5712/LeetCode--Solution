class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        maximum = max(nums)

        # Choose the maximum element every time
        return k * maximum + (k * (k - 1)) // 2