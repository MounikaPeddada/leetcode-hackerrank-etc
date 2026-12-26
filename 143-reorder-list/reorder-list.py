# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        #split the lists
        fast,slow=head.next,head
        while fast and fast.next :
            slow=slow.next
            fast = fast.next.next
        #reverse teh second half
        second=slow.next
        slow.next=prev=None
        while second:
            temp=second.next #store where second is pointing towards
            second.next=prev #set connection from second to prev node
            prev=second #update prev
            second=temp #update second to its next using stored relation in temp
        #now to merge the 2 lists
        temp2 = None
        curr=head
        second=prev
        while second:
            temp1=curr.next
            temp2=second.next
            curr.next=second
            second.next=temp1
            second=temp2
            curr=temp1
        return head
        