class Solution:

    def encode(self, strs: List[str]) -> str:
        print(strs)
        s = ""
        for i in strs:
            s += f'{len(i)}#{i}'
        print(s)
        return s
    def decode(self, s: str) -> List[str]:
        r = []
        i = 0
        while i < len(s):
            j = i
            while j < len(s) and s[j] != "#":
                j+=1
            l = int(s[i:j])
            r.append(s[j+1:j+1+l])
            i = j + l + 1

        return r
        pass
