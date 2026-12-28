class Solution:
    def findMin(self, nums: List[int]) -> int:
        

        l = 0
        r = len(nums)-1
        ans = 1001

 
        while l <= r:
            m  = l + (r-l) // 2
            ans = min(ans,nums[m])

            if nums[l] <= nums[r]:

                ans = min(ans,nums[l])
                break

            if nums[m] >=  nums[l]:
                l = m+1
            else:
             
                r = m-1
            
        return ans