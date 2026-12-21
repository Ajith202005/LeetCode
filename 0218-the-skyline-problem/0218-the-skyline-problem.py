
import heapq

class Solution(object):

    def getSkyline(self, buildings):

        events = []

        for left, right, height in buildings:
            events.append((left, -height, right))
            events.append((right, 0, 0))

        events.sort()

        result = []
        heap = [(0, float('inf'))]

        for x, height, right in events:

            while heap[0][1] <= x:
                heapq.heappop(heap)

            if height:
                heapq.heappush(heap, (height, right))

            while heap[0][1] <= x:
                heapq.heappop(heap)

            current = -heap[0][0]

            if not result or result[-1][1] != current:
                result.append([x, current])

        return result
