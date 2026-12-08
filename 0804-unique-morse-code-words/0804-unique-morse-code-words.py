class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        a="abcdefghijklmnopqrstuvwxyz"
        morse=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        mp={}
        for i in range(26):
            mp[a[i]]=morse[i]
        
        k=[]
        for i in words:
            s=""
            for j in range(len(i)):
                s+=mp[i[j]]
            k.append(s)
        
        return len(set(k))