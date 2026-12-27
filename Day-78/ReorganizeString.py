from collections import Counter
import heapq


class Solution:
    def reorganizeString(self, s: str) -> str:
        frequencies = Counter(s)

        if max(frequencies.values()) > (len(s) + 1) // 2:
            return ""

        heap = [(-count, char) for char, count in frequencies.items()]
        heapq.heapify(heap)

        result = []
        previous = None

        while heap:
            count, char = heapq.heappop(heap)
            result.append(char)

            if previous:
                heapq.heappush(heap, previous)

            count += 1

            if count < 0:
                previous = (count, char)
            else:
                previous = None

        return "".join(result)
