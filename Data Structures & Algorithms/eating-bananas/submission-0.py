class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles)
        result = right

        while right >= left:
            middle = (right+left)//2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/middle)

            if hours <= h:
                right = middle - 1
                result = min(result, middle)

            else:
                left = middle + 1

        return result
