class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for i in s:
            if i not in freq:
                freq[i]=0
            freq[i]+=1
        count=0
        sorted_key=sorted(freq,key=lambda x:freq[x])
        if k==0:
            return len(s)
        else:
            i=0
            temp=0
            while i<len(s) and len(freq)-temp>k:
                count+=freq[sorted_key[i]]
                i+=1
                temp+=1
            return count