class Solution:
    def trap(self, height: List[int]) -> int:
        left_top = 0
        right_top = 0
        left = 0
        right = len(height) - 1
        total = 0
        while right > left:
            if height[left] < left_top:
                total += left_top - height[left]

            if height[right] < right_top:
                total += right_top - height[right]

            left_top = max(left_top, height[left])
            right_top = max(right_top, height[right])

            if height[left] < height[right]:
                left += 1

            elif height[left] > height[right]:
                right -= 1

            else:
                left += 1

        return total
