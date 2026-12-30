class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # pair: (index, height)
        maxArea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, hgt = stack.pop()
                maxArea = max(maxArea, (i - idx)*hgt)
                start = idx
            stack.append((start, h))

        # Testing the remaining heights left in stack
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights)-i))
        
        return maxArea
            


        
            