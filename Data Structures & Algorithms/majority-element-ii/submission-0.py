class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        a=defaultdict(int)
        for i in nums:
            a[i]+=1
        res=[]
        t=len(nums)//3
        for i in a:
            if a[i]>t:
                res.append(i)
        return res