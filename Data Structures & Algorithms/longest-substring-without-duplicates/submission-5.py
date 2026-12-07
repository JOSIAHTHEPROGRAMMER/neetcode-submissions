class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        st = set()

        l = r=0
        m = 0



        while r < len(s):
           
            while r < len(s) and s[r] not in st:
                st.add(s[r]) 
                r+=1
            else:
                st.remove(s[l])
                l+=1
           

            m = max(m, r-l+1)

        return m


        