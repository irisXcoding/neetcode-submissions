from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # what we need
        missing = Counter(t)
        need = len(t)
        left = 0
        min_len = float("inf")
        min_str = ""
        for right, c in enumerate(s):
            missing[c] = missing.get(c, 0)-1
            if missing[c]>=0:
                need-=1
            # shrink left while need==0
            while need==0:
                missing[s[left]] = missing[s[left]]+1
                if missing[s[left]]>0:
                    need+=1
                if min_len>right-left+1:
                    min_str = s[left:right+1]
                    min_len=right-left+1
                left+=1
        return min_str


