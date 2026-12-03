class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        for index, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                previous_t, previous_index = stack.pop()
                result[previous_index] = index-previous_index
            stack.append((t, index))

        return result
