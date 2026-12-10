class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lmin = max(prices)
        profit = 0
        for i in prices:
            lmin = min(i,lmin)
            profit = max(profit,i- lmin) 
        return profit