class Solution:
    def secondHighest(self, s: str) -> int:
        first,second=-1,-1
        for i in s:
            if 48<=ord(i)<=57:
                if first<ord(i):
                    second=first
                    first=ord(i)
                elif first!=ord(i) and second<ord(i):
                    second=ord(i)
        return second if second==-1 else int(chr(second))