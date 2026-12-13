class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = []
        nums.sort()
        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]:
                continue

            left = i+1
            right = len(nums)-1

            while right > left:
                summ = num + nums[left] + nums[right]
                if summ > 0:
                    right -= 1
                elif summ < 0:
                    left += 1
                else:
                    results.append([num, nums[left], nums[right]])
                    left+=1
                    while right>left and nums[left] == nums[left-1]:
                        left += 1

        return results
