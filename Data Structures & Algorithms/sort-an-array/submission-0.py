class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        a=defaultdict(int)
        for i in nums:
            a[i]+=1
        res=[]
        minv=min(nums)
        maxv=max(nums)
        for i in range(minv,maxv+1):
            if i in a:
                res.extend([i]*a[i])
        return res
