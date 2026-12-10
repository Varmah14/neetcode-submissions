class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        left = 0
        count = {}
        max_freq = 0
        for i in range(0,len(s)):
            count[s[i]] = count.get(s[i], 0 ) + 1
            max_freq = max(max_freq , count[s[i]])

            while (i - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            ans = max(ans, i - left + 1)
        return ans


