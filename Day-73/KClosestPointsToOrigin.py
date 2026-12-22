import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points:
            distance = x * x + y * y

            # Negative distance makes the min heap act like a max heap.
            heapq.heappush(heap, (-distance, x, y))

            # Remove the farthest point whenever the heap exceeds k.
            if len(heap) > k:
                heapq.heappop(heap)

        return [[x, y] for distance, x, y in heap]
