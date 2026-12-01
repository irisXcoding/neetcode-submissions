class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0]*n
        res[0] = 1
        for idx in range(1, n):
            res[idx] = res[idx-1]*nums[idx-1]
        suffix = 1
        for idx in range(n-1, -1, -1):
            res[idx]=res[idx]*suffix
            suffix*=nums[idx]
        return res