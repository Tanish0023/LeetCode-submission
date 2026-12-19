class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = curr = nums[0]
        
        for i in nums[1:]:
            curr = max(i, curr + i)
            best = max(best, curr)

        return best