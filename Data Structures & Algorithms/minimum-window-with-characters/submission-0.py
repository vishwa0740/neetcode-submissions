class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t =="":
            return ""
        countT=defaultdict(int)
        for i in t:
            countT[i]+=1
        win=defaultdict(int)
        have=0
        need=len(countT)
        l=0
        res=[-1,-1]
        reslen=float("inf")
        for r in range(len(s)):
            c=s[r]
            win[c]+=1
            if c in countT and win[c]==countT[c]:
                have+=1
            while have==need:
                if (r-l+1)<reslen:
                    res=[l,r]
                    reslen=(r-l+1)
                win[s[l]]-=1
                if s[l] in countT and win[s[l]]<countT[s[l]]:
                    have-=1
                l+=1
        if reslen==float("inf"):
            return ""
        l,r=res
        return s[l:r+1]
