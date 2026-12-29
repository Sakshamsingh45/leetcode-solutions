class Solution:
    def minLights(self, lights: list[int]) -> int:
        stack=[]
        i=0
        n=len(lights)
        while i<n:
            if lights[i]==0:
                pass
            else:
                v=lights[i]
                st=max(0, i - v)
                ed=min(n - 1, i + v)
                while stack and st<stack[-1][1]:
                    mid=stack.pop()
                    st=max(0,min(st,mid[0]))
                    ed=min(n-1,max(ed,mid[1]))
                stack.append([st,ed])
            i+=1
        count=0
        j=0
        i=0
        while j<len(lights):
            if i<len(stack) and stack[i][0]<=j<=stack[i][1]:
                j=stack[i][1]+1
                i+=1
            elif j+1<len(lights) and lights[j]==0 and lights[j+1]==0:
                count+=1
                j=min(n-1,j+2)
                j+=1
                while i<len(stack) and stack[i][0]<=j<=stack[i][1]:
                    j=stack[i][1]+1
                    i+=1
            elif lights[j]==0:
                count+=1
                j+=1
        return count