class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prefix_sum = nums[0]
        max_sub = prefix_sum
        for i in range(1, len(nums)):
            cur = nums[i]
            prefix_sum = max(prefix_sum+cur, cur)
            max_sub = max(max_sub, prefix_sum)
        return max_sub