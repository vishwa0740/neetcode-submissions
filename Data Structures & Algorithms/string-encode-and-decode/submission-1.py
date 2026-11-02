class Solution:
    def encode(self, strs: List[str]) -> str:
        a=""
        for i in strs:
            a+=f"{len(i)}#{i}"
        return a
    def decode(self, a: str) -> List[str]:
        res=[]
        i=0
        while i<len(a):
            j=i
            while a[j]!="#":
                j+=1
            l=int(a[i:j])
            res.append(a[j+1:j+1+l])
            i=j+1+l
        return res