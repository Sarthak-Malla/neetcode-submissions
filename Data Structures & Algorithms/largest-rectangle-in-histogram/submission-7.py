class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        if n == 1:
            return heights[0]

        stack = []
        res = 0

        for i, h in enumerate(heights):
            if not stack:
                stack.append((i, h))
                continue
            
            idx = i
            res = max(res, h)
            while stack and stack[-1][1] >= h:
                idx, curr_h = stack.pop()
                res = max(res, (i - idx) * curr_h)
            
            stack.append((idx, h))
            
        for i, h in stack:
            res = max(res, (n - i) * h)
        
        return res