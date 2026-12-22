class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        arr = sorted(freq.values())

        if len(arr) <= k:
            return 0

        return sum(arr[:len(arr) - k])
