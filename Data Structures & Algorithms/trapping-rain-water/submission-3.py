class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        l=0
        r=len(height)-1
        res=0
        lm=height[l]
        rm=height[r]
        while l<r:
            if lm>=rm:
                r-=1
                rm=max(rm,height[r])
                res+=rm-height[r]
            else:
                l+=1
                lm=max(lm,height[l])
                res+=lm-height[l]
        return res