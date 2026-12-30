import numpy as np
class Solution(object):
    def maxProfit(self, n, edges, score):
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u
        size = 1 << n
        cnt = np.zeros(size, dtype=np.int8)
        for i in xrange(n):
            cnt[1 << i:2 << i] = cnt[:1 << i] + 1
        dp = np.full(size, -1, dtype=np.int32)
        dp[0] = 0
        for pos in xrange(1, n + 1):
            cur = np.flatnonzero(cnt == pos - 1)
            cur = cur[dp[cur] >= 0]
            for v in xrange(n):
                bit = 1 << v
                sel = cur[(cur & (bit | pre[v])) == pre[v]]
                nxt = sel | bit
                dp[nxt] = np.maximum(dp[nxt], dp[sel] + score[v] * pos)
        return int(dp[size - 1])
