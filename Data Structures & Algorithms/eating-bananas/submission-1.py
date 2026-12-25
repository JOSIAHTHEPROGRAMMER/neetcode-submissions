class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        k = 0
        ans = 0
        while l <=r:
            k = l + (r-l) // 2

            total  = 0

            for p in piles:
                total += math.ceil(p / k)
            
            if total <= h:
                ans = k
                r = k-1
            else:
                l = k+1
            
        
        return ans