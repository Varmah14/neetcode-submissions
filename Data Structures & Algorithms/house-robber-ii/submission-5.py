class Solution:
    def rob(self, nums1: List[int]) -> int:
        if len(nums1) == 1:
            return nums1[0]
        
        def helper(nums):
            dp =[0] * (len(nums) + 1)
        # dp[1] = nums[0]
            for i in range(1,len(nums)+1):
                dp[i] = max(dp[i-1] , nums[i-1] + dp[i-2] )
            return dp[-1]
        
        return max(helper(nums1[1:]), helper(nums1[:-1]))