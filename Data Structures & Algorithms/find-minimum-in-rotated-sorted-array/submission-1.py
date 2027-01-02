class Solution:
    def findMin(self, nums: list[int]) -> int:
        if nums[0]<nums[-1]:
            return nums[0]

        left, right = 0, len(nums)-1
        while right > left:
            middle = (right+left)//2
            if nums[middle]>nums[middle+1]:
                return nums[middle+1]
            if nums[middle]<nums[0]:
                right = middle
            elif nums[middle]>nums[-1]:
                left = middle + 1

        return nums[left]
