class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k==0:
            return False
        l=0
        a=set()
        for r in range(len(nums)):
            if r-l>k:
                a.remove(nums[l])
                l+=1
            if nums[r] in a:
                return True
            a.add(nums[r])
        return False
