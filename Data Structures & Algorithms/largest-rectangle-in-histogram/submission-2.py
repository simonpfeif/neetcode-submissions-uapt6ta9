class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (heights, index of the left bound)
        res = 0
        n = len(heights)

        for i, h in enumerate(heights):
            j = i
            while stack and stack[-1][0] > h:
                height, j = stack.pop()
                res = max(res, (height * (i - j)))
            stack.append((h, j))

        while stack:
            height, index = stack.pop()
            res = max(res, (height * (n - index)))
        return res

# res = 8
# stack: (height, index)
# (1,0)