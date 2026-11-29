class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = cur = 0
        for n in nums:
            if n == 1:
                cur += 1
                res = max(cur, res)
            else:
                cur = 0
        return res
        