class Solution:
    def maxArea(self, heights: List[int]) -> int:

        ma = 0
        l = 0
        n = len(heights)
        r = n-1


        while l < r:

            area = (r-l) * min(heights[l], heights[r])
            ma = max(ma,area)

            if heights[l] > heights[r]:
                r-=1
            else:
                l+=1
        return ma