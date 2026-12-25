from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []  # tails[k] = smallest tail of any increasing subsequence of length k+1

        for x in nums:
            i = bisect_left(tails, x)   # first index where tails[i] >= x
            if i == len(tails):
                tails.append(x)         # x extends the longest subsequence
            else:
                tails[i] = x            # x is a smaller tail for length i+1

        return len(tails)