class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []  # Stores indices of temperatures in decreasing order

        for i, temp in enumerate(temperatures):
            # Pop all previous days that are colder than today's temperature
            while stack and temp > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                result[prev_idx] = i - prev_idx
            stack.append(i)
        return result