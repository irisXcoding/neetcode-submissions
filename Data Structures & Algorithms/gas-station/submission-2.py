class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = 0
        tank = 0
        n = len(gas)
        start = 0
        for i in range(n):
            remain = gas[i]-cost[i]
            tank+=remain
            total+=remain
            if tank<0:
                tank = 0
                start = i+1
        return start if total>=0 else -1