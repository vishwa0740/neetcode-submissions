class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=sorted(zip(position,speed),reverse=True)
        s=[]
        for p,sp in pair: 
            t=(target-p)/sp
            if not s or t>s[-1]:
                s.append(t)

        return len(s)
