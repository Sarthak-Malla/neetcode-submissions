class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        """
        Each element represents height with a width of 1
        Each height also represents a rectangle of area height * 1

        if height < prev_height: largest areas is either unchanged or min(height, prev_height) * width
            here, width could start from before i - 1, where i is the current index

        Algorithm:
            1. Check if current bar has the largest area
            2. Check if current bar is of less height, then we remove all the larger elements from the stack
                and add with (index_of_popped, current_height).
                2.1. Check if this rectangle has a larger area
            3. Repeat
        """
        n = len(heights)
        if n == 1:
            return heights[0]
        
        stack = []
        res = 0

        for i, h in enumerate(heights):
            res = max(res, h)

            if not stack:
                stack.append((i, h))
                continue

            idx = i
            curr_h = h
            first_pop = True
            while stack and stack[-1][1] >= h:
                idx, curr_h = stack.pop()
                if first_pop:
                    right, right_h = idx, curr_h
                    first_pop = False
                
                res = max(res, (right - idx + 1) * curr_h)
            
            stack.append((idx, h))
            res = max(res, (i - idx + 1) * h)

        # final stack areas
        for i, h in stack:
            res = max(res, (n - i) * h)
        return res
