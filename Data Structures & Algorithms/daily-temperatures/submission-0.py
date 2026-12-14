class Solution:
    def dailyTemperatures(self, t: List[int]) -> List[int]:
        st = []

        ans = [0] * len(t)
        for i in range(len(t)):

            if not st:
                st.append([t[i],i])
            elif st[-1][0] >= t[i]:
                st.append([t[i],i])
            elif st[-1][0] < t[i]:
                while st and st[-1][0] < t[i]:
                    v, k = st.pop()
                    ans[k]= i-k

                st.append([t[i],i])
        
        return ans