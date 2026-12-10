class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        if "b" not in text or "a" not in text or "l" not in text or "o" not in text or "n" not in text:
            return 0

        return min(text.count('b'),text.count('a'),text.count('l')//2,text.count('o')//2,text.count('n'))