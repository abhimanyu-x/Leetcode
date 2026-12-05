import string
class Solution:
    def mostCommonWord(self,paragraph:str,banned:list[str])->str:
        paragraph=paragraph.translate(str.maketrans(string.punctuation," "*len(string.punctuation)))
        paragraph=paragraph.lower()
        x=paragraph.split()
        x=[i for i in x if i not in banned]
        return max(x,key=x.count)