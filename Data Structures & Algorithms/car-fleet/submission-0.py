class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for i in range(len(position)):
            result =  (target-position[i])//speed[i]
            while stack and stack[-1] <= result:
                stack.pop()
            stack.append(result)

        return len(stack)
