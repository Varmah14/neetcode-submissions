class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = {}
        window = {}
        for i in t:
            countT[i] = countT.get(i,0) + 1
        
        have = 0 
        need = len(countT)
        res = [0,0]
        reslen = float("inf")
        l = 0
        for i in range(len(s)):
            c = s[i]
            window[c] = window.get(c,0) + 1
            if c in countT and window[c] == countT[c]:
                have += 1
            
            while have == need: 
                if reslen > (i-l +1):
                    res = [l,i]
                    reslen = i - l + 1
                    
                
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l+=1
        l,r = res
        return s[l:r+1] if reslen != float("inf") else ""

