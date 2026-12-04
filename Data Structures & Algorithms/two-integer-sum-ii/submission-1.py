class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:


        l = 0
        s = len(numbers)-1
        r = s
        while l < r:
            n = numbers[r] + numbers[l]
  

            if n == target:
                return [l+1,r+1]
            elif n > target:
                r -=1
            else:
                l +=1
        
        return []

            
        



            
           
            
        
        return [0,0]







        