from typing import List

class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        total = sum(candies)

        if total < k:
            return 0

        left = 1
        right = min(max(candies), total // k)
        ans = 0

        while left <= right:
            mid = (left + right) // 2
            children = 0

            for pile in candies:
                children += pile // mid

            if children >= k:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans
