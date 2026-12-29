class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_length = len(nums)
        prefix = [1] * nums_length

        for index in range(1, nums_length):
            prefix[index] = nums[index-1]*prefix[index-1]

        postfix = nums[-1]
        for index in range(1, nums_length):
            postfix_index = -index-1
            postfix = nums[postfix_index+1]*postfix
            prefix[index] *= postfix
            
        return prefix
