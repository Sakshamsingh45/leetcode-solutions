class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        my_dict={}
        for i in bulbs:
            if i not in my_dict:
                my_dict[i]=False
            my_dict[i]=not my_dict[i]
        return sorted([x for x in my_dict if my_dict[x]==True])