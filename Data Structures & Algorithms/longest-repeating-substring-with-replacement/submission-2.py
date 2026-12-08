class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = {}

        ma = 0
        mf = 0
       
           

        
        l=r= 0


        while r < len(s):
            mp[s[r]] = mp.get(s[r],0) + 1        
            mf = max(mf,mp[s[r]])
            while (r - l + 1) - mf > k:
                mp[s[l]] -=1    
                l+=1

         
            ma = max(ma,r-l+1)   
            r+=1
            



    

        
        return ma


    

            
            
         
            