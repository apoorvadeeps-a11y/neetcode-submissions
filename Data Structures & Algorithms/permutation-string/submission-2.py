class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i = 0
        k = len(s1)

        while i < len(s2):
            slit = s2[i : i + k]

            if len(slit) == k:
                match = True
                for ch in s1:
                    if slit.count(ch) != s1.count(ch):
                        match = False
                        break
                if match:
                    return True

            i += 1

        return False