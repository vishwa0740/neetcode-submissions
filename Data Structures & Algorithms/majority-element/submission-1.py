class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        a=defaultdict(int)
        for i in nums:
            a[i]+=1
        return max(a,key=a.get)