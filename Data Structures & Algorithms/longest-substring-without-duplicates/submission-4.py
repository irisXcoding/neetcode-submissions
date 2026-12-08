class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        _dict = {}
        left = 0
        n = len(s)
        max_len = 0
        for right in range(n):
            _dict[s[right]] = _dict.get(s[right], 0)+1
            while _dict[s[right]]>1:
                _dict[s[left]] = _dict.get(s[left], 0)-1
                left+=1
            max_len = max(max_len, right-left+1)
        return max_len