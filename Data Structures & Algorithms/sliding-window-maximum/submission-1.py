class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        output = []
        for right in range(k, len(nums)+1):
            left = right-k
            output.append(max(nums[left:right]))

        return output
