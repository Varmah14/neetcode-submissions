class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sub = ""
        maxl = 0
        for i in s:
            if i in sub:
                maxl = max(maxl,len(sub))
                sub = sub[sub.index(i) +1:] + i
            else:
                sub = sub+i
        return len(sub) if len(sub) > maxl else maxl