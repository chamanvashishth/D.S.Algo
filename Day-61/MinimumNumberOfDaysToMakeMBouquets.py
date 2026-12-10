from typing import List

class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1

        def canMake(days):
            flowers = 0
            bouquets = 0

            for day in bloomDay:
                if day <= days:
                    flowers += 1

                    if flowers == k:
                        bouquets += 1
                        flowers = 0

                        if bouquets == m:
                            return True
                else:
                    flowers = 0

            return False

        left = min(bloomDay)
        right = max(bloomDay)

        while left < right:
            mid = (left + right) // 2

            if canMake(mid):
                right = mid
            else:
                left = mid + 1

        return left
