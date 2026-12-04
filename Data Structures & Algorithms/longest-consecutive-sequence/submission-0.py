class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)

        mc = 0


        for n in nums:

            if n-1 not in arr:
                c=1
                a = n +1
                while a in arr:
                    a+=1
                    c+=1

                mc = max(mc,c)
             
                

        return mc
