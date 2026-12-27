class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        cur_max = nums[0]
        cur_min = nums[0]
        max_total = nums[0]
        for i in range(1,len(nums)):
            candidate = (nums[i], cur_max * nums[i] ,cur_min * nums[i])
            cur_min = min(candidate)
            cur_max = max(candidate)
            max_total = max(cur_max, max_total)
        return max_total