from collections import Counter
class Solution(object):
    def kthDistinct(self, arr, k):
        counts = Counter(arr)
        for word in arr:
            if counts[word] == 1:
                k -= 1
                if k == 0:
                    return word
        return ""
