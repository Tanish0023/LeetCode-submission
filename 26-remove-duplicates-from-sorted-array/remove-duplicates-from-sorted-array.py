class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l = len(nums)
        if l < 2:
            return l

        c = 1
        j = 0
        for i in range(1, l):
            if nums[j] != nums[i]:
                c += 1
                j += 1
                nums[j] = nums[i]


        return c