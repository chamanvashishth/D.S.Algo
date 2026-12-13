from typing import List

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2
            required_days = 1
            load = 0

            for weight in weights:
                if load + weight > mid:
                    required_days += 1
                    load = 0

                load += weight

            if required_days <= days:
                right = mid
            else:
                left = mid + 1

        return left
