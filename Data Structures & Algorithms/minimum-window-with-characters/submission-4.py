class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""
        


        freq1 = [0] * 52

        for c in t:
            index = ord(c) - ord('a') if c.islower() else ord(c) - ord('A') + 26
            freq1[index] += 1

        freq2 = [0] * 52

        l = 0
        ml = 0
        mr = float('inf')

        matches = 0
        required = sum(1 for x in freq1 if x > 0)

        for r in range(len(s)):
            index = ord(s[r]) - ord('a') if s[r].islower() else ord(s[r]) - ord('A') + 26

            freq2[index] += 1

            if freq1[index] > 0 and freq2[index] == freq1[index]:
                matches += 1
            

            check = matches == required

            while check:
                if r - l + 1 < mr - ml:
                    ml = l
                    mr = r + 1

                index = ord(s[l]) - ord('a') if s[l].islower() else ord(s[l]) - ord('A') + 26

                if freq1[index] > 0 and freq2[index] == freq1[index]:
                    matches -= 1

                freq2[index] -= 1
                l+=1
                check = matches == required

        return "" if mr == float('inf') else s[ml:mr]