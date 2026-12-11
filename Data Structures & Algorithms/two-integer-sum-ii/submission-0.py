class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        numbers_length = len(numbers)
        left = 0
        right = numbers_length -1
        while right > left:
            if numbers[left] + numbers[right] == target:
                return [left+1, right+1]
            if numbers[left] + numbers[right] > target:
                right -= 1
            if numbers[left] + numbers[right] < target:
                left += 1
