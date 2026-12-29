class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        output = []
        que = collections.deque()
        left=right=0

        while right < len(nums):
            while que and nums[que[-1]] < nums[right]:
                que.pop()
            que.append(right)

            if left > que[0]:
                que.popleft()

            if (right+1)>=k:
                output.append(nums[que[0]])
                left+=1

            right+=1        

        return output
