class Solution:
    def search(self, nums: list[int], target: int) -> int:
        result = -1

        last = len(nums)
        first = 0

        for i in range(len(nums)):
            index = (first+last) // 2
            if nums[index] == target:
                return index
            elif nums[index] < target:
                first = index

            elif nums[index] > target:
                last = index

        return result
