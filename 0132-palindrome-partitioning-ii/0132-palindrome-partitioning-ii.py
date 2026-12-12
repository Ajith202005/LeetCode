class Solution(object):
    def minCut(self, s):
        n = len(s)
        dp = [0] * n

        for i in range(n):
            dp[i] = i

        for i in range(n):
            # Odd length palindrome
            l = i
            r = i

            while l >= 0 and r < n and s[l] == s[r]:
                if l == 0:
                    dp[r] = 0
                else:
                    dp[r] = min(dp[r], dp[l - 1] + 1)

                l -= 1
                r += 1

            # Even length palindrome
            l = i
            r = i + 1

            while l >= 0 and r < n and s[l] == s[r]:
                if l == 0:
                    dp[r] = 0
                else:
                    dp[r] = min(dp[r], dp[l - 1] + 1)

                l -= 1
                r += 1

        return dp[n - 1]