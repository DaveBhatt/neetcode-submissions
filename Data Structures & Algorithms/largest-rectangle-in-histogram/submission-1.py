class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # pair: (index, height)
        maxArea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, hgt = stack.pop()
                start = idx
                maxArea = max(maxArea, hgt * (i - idx))
            stack.append((start, h))

        # Checking if remaining heights in stack amount to area greater than
        # maxArea.
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights)-i))
        
        return maxArea