class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        tank, total, start = 0, 0, 0
        for i, g in enumerate(gas):
            diff = g-cost[i]
            total+=diff
            tank+=diff
            if tank<0:
                start = i+1
                tank =0
        return start if total>=0 else -1