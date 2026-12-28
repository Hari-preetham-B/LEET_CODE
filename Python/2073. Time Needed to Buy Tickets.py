class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        total = 0
        for i, need in enumerate(tickets):
            if i <= k:
                total += min(need, tickets[k])
            else:
                total += min(need, tickets[k] - 1)
        return total
        
