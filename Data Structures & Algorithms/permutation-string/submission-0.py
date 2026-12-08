class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1c={}
        for i in s1:
            s1c[i]=1+s1c.get(i,0)
        l=0
        for r in range(len(s2)):
            s1c[s2[r]]=s1c.get(s2[r],0)-1
            while s1c[s2[r]]<0:
                s1c[s2[l]]+=1
                l+=1
            if (r-l+1)==len(s1):
                return True
        return False