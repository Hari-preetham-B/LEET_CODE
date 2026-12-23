class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}
        total = 0
        ans = 0
        n = len(s)

        for i in range(n):
            c = s[i]
            prev = last.get(c, -1)

            total += i - prev
            ans += total

            last[c] = i

        return ans
