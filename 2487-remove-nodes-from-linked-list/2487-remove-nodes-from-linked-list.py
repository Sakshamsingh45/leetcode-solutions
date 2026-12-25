# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        stack=[]
        temp=head
        while temp!=None:
            while stack and (stack[-1].val<temp.val):
                stack.pop()
            stack.append(temp)
            temp=temp.next
        temp=dummy=ListNode(0,None)
        for i in stack:
            temp.next=i
            temp=temp.next
        temp.next=None
        return dummy.next
