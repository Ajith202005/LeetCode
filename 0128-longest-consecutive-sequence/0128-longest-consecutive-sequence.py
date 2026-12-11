class Solution(object):
    def longestConsecutive(self, nums):
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet:
                count = 1
                current = num

                while current + 1 in numSet:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest