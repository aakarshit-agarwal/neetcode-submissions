# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = list1, list2
        head, tail = None, None

        while curr1 != None and curr2 != None:
            curr = None
            if curr1.val <= curr2.val:
                curr = curr1
                curr1 = curr1.next
            else:
                curr = curr2
                curr2 = curr2.next

            if head is None:
                head = tail = curr
            else:
                tail.next = curr
                tail = tail.next
        
        if curr1 is not None:
            if tail is None:
                tail = curr1
                head = tail
            else:
                tail.next = curr1
        if curr2 is not None:
            if tail is None:
                tail = curr2
                head = tail
            else:
                tail.next = curr2

        return head
