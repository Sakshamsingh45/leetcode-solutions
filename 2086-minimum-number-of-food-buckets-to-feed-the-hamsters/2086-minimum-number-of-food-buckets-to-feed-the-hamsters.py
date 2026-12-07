class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count=0
        prev=-1
        count
        for i in range(len(hamsters)):
            if hamsters[i]=="H":
                if  (i-1>=0 and hamsters[i-1]==".") and (i+1<len(hamsters) and hamsters[i+1]=="."):
                    if i-1!=prev:
                        count+=1
                        prev=i+1
                elif (i-1>=0 and hamsters[i-1]=="."):
                    if i-1!=prev:
                        count+=1
                elif (i+1<len(hamsters) and hamsters[i+1]=="."):
                    count+=1
                    prev=i+1
                elif (i+1<len(hamsters)-1 and i==0 and hamsters[i+1]==".") or   (i-1>=0 and i==len(hamsters)-1 and hamsters[i-1]=="."):
                    count+=1
                    prev=i+1
                else:
                    return -1
        return count