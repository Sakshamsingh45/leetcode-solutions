class Solution:
    def isNumber(self, s: str) -> bool:
        count_d=0
        count_e=0
        count_sign=0
        flag=False
        if "" or s[0]=="e" or s[0]=="E":
            return False
        for idx,i in enumerate(s):
            if i==".":
                count_sign,count_e=0,0
                count_d+=1
                if count_d>1:
                    return False
                if idx>0 and s[idx-1].isdigit():
                    flag=True
                elif idx+1<len(s) and s[idx+1].isdigit():
                    flag=True
                else:
                    return False
            elif i=="e" or i=="E" :
                count_e+=1
                count_sign=0
                count_d=1
                if not(idx+1<len(s)):
                    return False
                flag=False
                if count_e>1:
                    return False
            elif i=="-" or i=="+":
                count_sign+=1
                if (idx>0 and s[idx-1].isdigit()) or count_sign>1 or not(idx+1<len(s)) or not(s[idx+1].isdigit() or s[idx+1]=="."):
                    return False
                flag=False
            elif i.isdigit():
                flag=True
            else:
                return False
        return flag