class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        a={}
        b=[]
        for i in range(len(nums)+1):
            b.append([])
        for i in nums:
            a[i]=1+a.get(i,0)
        for i,n in a.items():
            b[n].append(i)
        c=[]
        for i in range(len(b)-1,0,-1):
            for j in b[i]:
                c.append(j)
                if k==len(c):
                    return c
