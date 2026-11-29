class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        mp = {}


        for i in range(len(nums)):

            p = target - nums[i]
            if p in mp:
                return [mp[p], i]
                
            mp[nums[i]] = i

        