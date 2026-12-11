class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        numbers_length = len(numbers)
        left = 0
        right = numbers_length -1
        while right > left:
            summ = numbers[left] + numbers[right]
            if summ == target:
                return [left+1, right+1]
            if summ > target:
                right -= 1
            else:
                left += 1
