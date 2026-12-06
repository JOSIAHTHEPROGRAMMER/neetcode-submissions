class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        ma = 0
        l = 0
        r = 1

        while r < len(prices):

            p = prices[r] - prices[l] 
            ma = max(p,ma)

            if prices[l] >= prices[r]:
                l=r
         
            r+=1
        
        return ma




        