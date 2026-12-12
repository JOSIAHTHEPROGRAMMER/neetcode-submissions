class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []


        for c in tokens:

            if c.isdigit() or len(c) >=2:
                st.append(int(c))

            else:
                b = st.pop()
                a = st.pop()
                d = 0

                if c == '+':
                    d = a + b

                elif c == '-':
                    d = a-b

                elif c== '*':
                    d = a * b

                elif c== '/':
                  d =  math.trunc(a / b) 
                
                st.append(d)
        
        return st.pop()
                



