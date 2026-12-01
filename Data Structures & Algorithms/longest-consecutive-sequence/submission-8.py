class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        _max = 0
        num_set = set(nums)
        for x in num_set:
            if x-1 not in num_set:
                cur, len = x, 1
                while cur+1 in num_set:
                    len+=1
                    cur+=1
                _max = max(len, _max)
        return _max