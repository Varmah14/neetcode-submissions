class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l =0
        r = len(nums) -1
        while l < r:
            m = (l +r)//2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m +1
            
        pivot  = l 
        
        def binary_search(l,r ,target):
            if nums[l] > target or nums[r] < target:
                return -1
            while l <= r:
                mid = (l + r)//2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    l = mid+1
                else:
                    r = mid -1
            return -1
        lp = binary_search(0, pivot - 1 ,target) 
        sp = binary_search(pivot,len(nums)-1 ,target) 
        return lp if sp == -1 else sp 