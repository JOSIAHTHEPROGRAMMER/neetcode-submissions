class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums)-1
        def binarySearch(l,r):
            nonlocal nums
            if l > r:
                return -1
            m = (l+r) // 2

            if nums[m] == target:
                return m
            elif nums[m] > target:
                r = m-1
            else:
                l = m+1
            return binarySearch(l,r)
        

        return binarySearch(l,r)


        