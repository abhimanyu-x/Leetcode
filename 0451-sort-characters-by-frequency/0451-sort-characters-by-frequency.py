class Solution:
    def frequencySort(self, s: str) -> str:
        mp={}
        for i in s:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        mp=dict(sorted(mp.items(),key=lambda x: x[1],reverse=True))
        k=[]
        for i in mp:
            k.append(i*mp[i])
        
        return "".join(k)