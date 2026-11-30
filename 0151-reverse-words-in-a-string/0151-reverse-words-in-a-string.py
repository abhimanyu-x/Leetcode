class Solution:
    def reverseWords(self, s: str) -> str:
        k=s.strip()
        x=k.split()
        return " ".join(x[::-1])