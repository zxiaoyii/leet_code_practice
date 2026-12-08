class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold, sold, rest = -prices[0], float('-inf'), 0
        for p in prices[1:]:
            hold, sold, rest = max(hold, rest -p), hold + p, max(rest, sold)
        return max(sold, rest)