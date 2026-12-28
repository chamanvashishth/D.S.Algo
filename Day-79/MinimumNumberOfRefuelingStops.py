import heapq
from typing import List


class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: List[List[int]]) -> int:
        max_heap = []
        fuel = startFuel
        previous_position = 0
        stops = 0

        for position, station_fuel in stations + [[target, 0]]:
            fuel -= position - previous_position

            while fuel < 0 and max_heap:
                fuel -= heapq.heappop(max_heap)
                stops += 1

            if fuel < 0:
                return -1

            heapq.heappush(max_heap, -station_fuel)
            previous_position = position

        return stops
