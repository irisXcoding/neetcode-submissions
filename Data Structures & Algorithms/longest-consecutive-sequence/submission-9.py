class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_len = 0
        for num in num_set:
            if num-1 not in num_set:
                cur, len = num, 0
                while cur in num_set:
                    cur+=1
                    len+=1
                max_len = max(len, max_len)
        return max_len