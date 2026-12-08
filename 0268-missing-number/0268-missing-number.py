class Solution(object):
    def missingNumber(self, nums):
        miss=len(nums)
        for i in range(len(nums)):
            miss=miss^i^nums[i]

        return miss
        


        