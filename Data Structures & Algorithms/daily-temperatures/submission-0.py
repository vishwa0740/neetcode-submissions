class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s=[]
        res=[0]*len(temperatures)
        for i,n in enumerate(temperatures):
            while s and n>s[-1][0]:
                _,si=s.pop()
                res[si]=i-si
            s.append([n,i])
        return res