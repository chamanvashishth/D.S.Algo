from typing import List


class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        rows = []

        for i, row in enumerate(mat):
            # Find the first position containing 0.
            left, right = 0, len(row)

            while left < right:
                mid = left + (right - left) // 2

                if row[mid] == 1:
                    left = mid + 1
                else:
                    right = mid

            # left is the number of soldiers in this row.
            rows.append((left, i))

        # Sort by soldier count, then by row index.
        rows.sort()

        return [index for soldiers, index in rows[:k]]
