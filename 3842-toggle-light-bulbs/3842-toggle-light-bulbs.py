class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        my_dict={}
        for i in bulbs:
            if i not in my_dict:
                my_dict[i]=False
            my_dict[i]=not my_dict[i]
        arr=[]
        for i in range(1,101):
            if i in my_dict and my_dict[i]==True:
                arr.append(i)
        return arr