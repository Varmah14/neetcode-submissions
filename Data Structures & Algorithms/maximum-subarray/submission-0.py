class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        arr_sum = 0
        max_sum = -float("inf")
        for i in nums:
            arr_sum += i
            max_sum = max(arr_sum,max_sum)
            if arr_sum < 0:
                arr_sum = 0
        return max_sum
