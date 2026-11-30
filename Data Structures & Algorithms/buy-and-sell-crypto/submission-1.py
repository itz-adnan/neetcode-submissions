class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 #left: sell. right: buy
        maxP = 0

        while r < len(prices):
            #profitable?
            if prices[r] > prices[l]:
                currP = prices[r] - prices[l]
                maxP = max(maxP, currP)
            else:
                l = r
            r += 1

        return maxP