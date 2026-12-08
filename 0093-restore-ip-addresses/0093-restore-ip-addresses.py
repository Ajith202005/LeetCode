
class Solution(object):
    def restoreIpAddresses(self, s):
        result = []

        def backtrack(start, path):
            # IP must contain exactly 4 parts
            if len(path) == 4:
                if start == len(s):
                    result.append(".".join(path))
                return

            # Try 1, 2, or 3 digits
            for length in range(1, 4):
                if start + length > len(s):
                    break

                part = s[start:start + length]

                # Check leading zeros
                if len(part) > 1 and part[0] == '0':
                    continue

                # Check range
                if int(part) > 255:
                    continue

                backtrack(start + length, path + [part])

        backtrack(0, [])
        return result
