class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        mn_idx,mn_val=0,float("inf")
        sm_bf,sm_af=0,sum(nums)
        for i in range(n):
            sm_bf+=nums[i]
            sm_af-=nums[i]
            if i==n-1:
                val=abs((sm_bf//(i+1)))
            else:
                val=abs((sm_bf//(i+1))-(sm_af//(n-i-1)))
            if val<mn_val:
                mn_val=val
                mn_idx=i
        return mn_idx

