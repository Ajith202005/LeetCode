
class Solution(object):

    def shortestPalindrome(self, s):

        reverse = s[::-1]
        text = s + "#" + reverse

        lps = [0] * len(text)

        for i in range(1, len(text)):
            j = lps[i - 1]

            while j > 0 and text[i] != text[j]:
                j = lps[j - 1]

            if text[i] == text[j]:
                j += 1

            lps[i] = j

        count = lps[-1]

        return reverse[:len(s) - count] + s
