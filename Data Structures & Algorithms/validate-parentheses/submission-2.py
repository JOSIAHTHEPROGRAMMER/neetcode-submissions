class Solution:
    def isValid(self, s: str) -> bool:

        st = []
        p = 0
        l = 0

        pairs = { ']': '[',')': '(', '}': '{'}


        for c in s:
            if c == '[' or c == '(' or c == '{':
                st.append(c)

            elif st and c in pairs and st[-1] == pairs[c]:
                st.pop()

            else:
                return False

        return len(st) == 0

