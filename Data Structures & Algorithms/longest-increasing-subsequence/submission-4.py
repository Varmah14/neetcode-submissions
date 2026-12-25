class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = [1] * len(nums)
        res[-1] = 1
        if len(nums) == 1:
            return 1
        for i in range(len(nums)-2,-1,-1):
            for j in range(1,len(nums) - i):
                if nums[i+j] > nums[i]:
                    res[i] = max(res[i+j] +1 ,res[i])
        return max(res)