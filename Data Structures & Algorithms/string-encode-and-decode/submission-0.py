class Solution:
    def encode(self, strs: List[str]) -> str:
        x = "".join(f"{len(s)}#{s}" for s in strs)  # changed: str(strs) -> length-prefixed framing
        return x

    def decode(self, s: str) -> List[str]:
        y = []  # changed: list(s) -> collect decoded strings
        i = 0
        while i < len(s):
            j = s.find("#", i)
            n = int(s[i:j])
            y.append(s[j + 1 : j + 1 + n])
            i = j + 1 + n
        return y