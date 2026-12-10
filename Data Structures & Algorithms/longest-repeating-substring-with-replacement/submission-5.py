class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_freq = 0
        left = 0
        count = {}
        ans = 0
        for i in range(len(s)):
            count[s[i]] = count.get(s[i],0) + 1
            # max_freq = max(max_freq,count[s[i]])

            while i - left + 1 - max(count.values()) > k:
                count[s[left]]-=1
                left +=1
                
            
            ans = max(ans,i - left + 1)
        return ans

