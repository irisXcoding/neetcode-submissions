class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for p1 in range(n - 1):
            if p1 > 0 and nums[p1] == nums[p1 - 1]:
                continue
            p2, p3 = p1 + 1, n - 1
            while p2 < p3:
                if nums[p1] + nums[p2] + nums[p3] > 0:
                    p3 -= 1
                elif nums[p1] + nums[p2] + nums[p3] < 0:
                    p2 += 1
                else:
                    res.append([nums[p1], nums[p2], nums[p3]])
                    p3 -= 1
                    p2 += 1
                    while p2 < p3 and nums[p2] == nums[p2 - 1]:
                        p2 += 1
        return res
