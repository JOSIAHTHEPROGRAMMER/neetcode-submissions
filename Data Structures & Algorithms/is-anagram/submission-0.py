class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) > len(t) or len(s) < len(t):
            return False

        mp = {}
       
        
        
        for c in s:
            if c in mp:
                mp[c] +=1
            else: 
                mp[c] = 1
        
        for c in t:
            if c in mp:
                mp[c] -=1
            else: 
                return False

        for value in mp.values():
            if value != 0:
                return False



        return True
        