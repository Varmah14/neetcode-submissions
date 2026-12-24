class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = max(max(nums), len(nums)) 
        return int(n*(n+1)/2 - sum(nums))