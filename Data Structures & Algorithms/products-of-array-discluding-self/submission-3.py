class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        for n in nums:
            if n == 0:
                continue
            product *= n

        result = [product//n for n in nums if n != 0]
        return result