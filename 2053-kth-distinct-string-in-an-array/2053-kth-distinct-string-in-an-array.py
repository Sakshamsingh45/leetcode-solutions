class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for i in arr:
            if i not in freq:
                freq[i]=0
            freq[i]+=1
        count=0
        for i in arr:
            if freq[i]==1:
                count+=1
            if count==k:
                return i
        return ""