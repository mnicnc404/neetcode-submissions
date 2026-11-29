class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        offset = 0
        for i in range(len(nums)):
            x = nums[i]
            if x == val:
                offset += 1
            else:
                if offset > 0:
                    nums[i - offset] = nums[i]
        return len(nums) - offset