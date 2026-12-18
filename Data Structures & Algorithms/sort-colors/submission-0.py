class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        a=defaultdict(int)
        for i in nums:
            a[i]+=1
        idx=0
        for i in range(3):
            for j in range(a[i]):
                nums[idx]=i
                idx+=1
        return nums