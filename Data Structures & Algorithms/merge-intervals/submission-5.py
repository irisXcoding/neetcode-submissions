class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        stack = []
        for interval in intervals:
            if not stack or stack[-1][1]<interval[0]:
                stack.append(interval)
            else:
                last_item = stack.pop()
                new = [last_item[0], max(last_item[1], interval[1])]
                stack.append(new)
        return stack