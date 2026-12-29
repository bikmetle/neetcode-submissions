class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        window_count = {}
        for i in range(k):
            number = nums[i]
            window_count[number] = 1 + window_count.get(number, 0)
        output = []
        output.append(max(window_count))
        for right in range(k, len(nums)):
            window_count[nums[right]] = 1 + window_count.get(nums[right], 0)
            left_number = nums[right-k]
            if window_count[left_number] == 1:
                del window_count[left_number]
            else:
                window_count[left_number] -= 1 
            output.append(max(window_count))

        return output
