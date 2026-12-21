
class Solution(object):

    def rob(self, nums):

        if len(nums) == 1:
            return nums[0]

        def helper(nums):

            previous = 0
            current = 0

            for money in nums:
                temp = max(current, previous + money)
                previous = current
                current = temp

            return current

        return max(helper(nums[:-1]), helper(nums[1:]))
