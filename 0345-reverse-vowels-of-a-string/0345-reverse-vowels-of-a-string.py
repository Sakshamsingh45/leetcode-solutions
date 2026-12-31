class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels=["A","a","E","e","I","i","O","o","U","u"]
        st=list(s)
        i,j=0,len(s)-1
        while i<=j:
            if i==j:
                return "".join(st)
            if st[i] in vowels and st[j] in vowels:
                st[i],st[j]=st[j],st[i]
                i+=1
                j-=1
            elif st[i] in vowels:
                while i<=j and st[j] not in vowels:
                    if i==j:
                        return "".join(st)
                    j-=1
                st[i],st[j]=st[j],st[i]
                i+=1
                j-=1
            elif st[j] in vowels:
                while i<=j and st[i] not in vowels:
                    if i==j:
                        return "".join(st)
                    i+=1
                st[i],st[j]=st[j],st[i]
                i+=1
                j-=1
            else:
                i+=1
                j-=1
        return "".join(st)