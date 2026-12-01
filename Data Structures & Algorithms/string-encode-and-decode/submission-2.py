class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in range(len(strs)):
            s = s + str(len(strs[i])) + '#'  + strs[i]
        
        return s
        


    def decode(self, s: str) -> List[str]:
        ans = []

        w = ""
        k = 0
        while k <  len(s):
            if s[k] == '#':
                msg = ""
                k+=1
                #  5 # H ello5#World
                if int(w) > 0:
                    for k in range(k, k+int(w)):
                        msg = msg + s[k]
                 
                    k+=1
                    
                ans.append(msg)
                w = ""
            else:
                w = w + s[k]
                k+=1

        return ans

          

             
