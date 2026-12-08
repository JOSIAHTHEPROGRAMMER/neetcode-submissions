class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        freq1 = [0] * 26

        for c in s1:
            freq1[ord(c)- ord('a')]+=1

        freq2 = [0] * 26

        l = 0
        r = 0
        n = len(s1)
        
        for r in range(len(s2)):
            freq2[ord(s2[r]) - ord('a')]+=1
            c = 0
            if r-l+1 == n:
                for i in range(26):

                    if freq1[i] != 0 and freq1[i] == freq2[i]:
                        c+=freq2[i]
                    elif freq1[i] != freq2[i]: break

               
                if c== n:
                    return True

                freq2[ord(s2[l]) - ord('a')]-=1
                l+=1
           
        

        return False



            

