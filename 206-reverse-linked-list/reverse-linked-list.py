# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        #iterative version 
        if not head:
            return None #case for empty linked list
        newHead=head
        if head.next:
            newHead= self.reverseList(head.next) #step 1 : call till it reaches last node
            head.next.next=head   #step 2 : make a direction from next node towards current node 
        head.next=None #step 3 : remove old link from current
        return newHead

        
        