class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        l = 0
        for i in nums:
            if i-1 not in nums:
                c = 1
                current_num = i
                while current_num +1 in nums:
                    c+=1
                    current_num+=1
                l = max(l,c)
        return l