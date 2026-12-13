
class Solution:

    def gcd(self, a, b):
        a = abs(a)
        b = abs(b)

        while b:
            a, b = b, a % b

        return a

    def maxPoints(self, points):
        n = len(points)

        if n <= 2:
            return n

        result = 0

        for i in range(n):
            slopes = {}
            duplicates = 0
            maximum = 0

            for j in range(i + 1, n):

                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]

                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue

                if dx == 0:
                    slope = (1, 0)

                elif dy == 0:
                    slope = (0, 1)

                else:
                    g = self.gcd(dx, dy)

                    dx //= g
                    dy //= g

                    if dx < 0:
                        dx = -dx
                        dy = -dy

                    slope = (dy, dx)

                slopes[slope] = slopes.get(slope, 0) + 1

                maximum = max(maximum, slopes[slope])

            result = max(result, maximum + duplicates + 1)

        return result
