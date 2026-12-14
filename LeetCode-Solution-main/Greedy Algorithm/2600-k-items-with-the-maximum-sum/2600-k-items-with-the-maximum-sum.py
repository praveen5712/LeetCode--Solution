class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int,
                             numNegOnes: int, k: int) -> int:
        # Take as many 1s as possible
        ones = min(k, numOnes)
        k -= ones

        # Take 0s next
        zeros = min(k, numZeros)
        k -= zeros

        # Remaining items must be -1
        return ones - k