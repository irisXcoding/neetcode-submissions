class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        left = 0
        _dict = {}
        max_len = 0
        for right, c in enumerate(s):
            _dict[c]=_dict.get(c, 0)+1
            while _dict.get(c, 0)>1:
                _dict[s[left]]=_dict[s[left]]-1
                left+=1
                max_len = max(max_len, right-left+1)
        max_len = max(max_len, right-left+1)
        return max_len