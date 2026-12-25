class Solution:
    def canJump(self, nums: List[int]) -> bool:
        res = [False] * len(nums)
        res[-1] = True
        for i in range(len(nums)-2,-1,-1):
            for ind in range(1,nums[i]+1):
                res[i] = res[i] or res[i+ind]
        print(res)
        return res[0]

