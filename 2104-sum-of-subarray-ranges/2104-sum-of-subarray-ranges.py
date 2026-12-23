class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans=0
        stack=[]
        for right in range(len(nums)+1):
            while stack and (right==len(nums) or nums[stack[-1]]>=nums[right]):
                temp=stack.pop()
                left=-1 if not stack else stack[-1]
                ans-=nums[temp]*(temp-left)*(right-temp)
            stack.append(right)
        stack.clear()
        for right in range(len(nums)+1):
            while stack and (right==len(nums) or nums[stack[-1]]<=nums[right]):
                temp=stack.pop()
                left=-1 if not stack else stack[-1]
                ans+=nums[temp]*(temp-left)*(right-temp)
            stack.append(right)
        return ans