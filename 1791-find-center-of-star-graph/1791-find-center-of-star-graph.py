class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq={}
        for i in edges:
            if i[0] not in freq:
                freq[i[0]]=0
            if i[1] not in freq:
                freq[i[1]]=0
            freq[i[0]]+=1
            freq[i[1]]+=1
        for i in freq:
            if freq[i]==len(freq)-1:
                return i
                