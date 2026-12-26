# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        # constant memory- 2 pointers approach
        fast,slow=head.next,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        second=slow.next
        slow.next=None
        prev=None
        while second:
            temp1=second.next
            second.next=prev
            prev=second
            second=temp1
            #we reversed the second half with this
        second=prev
        first=head
        while second:
            if(first.val != second.val):
                return False
            first=first.next
            second=second.next
        return True
        