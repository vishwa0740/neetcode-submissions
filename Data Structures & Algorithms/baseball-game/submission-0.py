class Solution:
    def calPoints(self, operations: List[str]) -> int:
        t=[]
        for i in operations:
            if i=="+":
                t.append(t[-1]+t[-2])
            elif i=="C":
                t.pop()
            elif i=="D":
                t.append(2*t[-1])
            else:
                t.append(int(i))
        return sum(t)