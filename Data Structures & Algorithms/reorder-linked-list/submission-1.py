# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast and fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        list1, list2 = head, slow.next
        slow.next = None


        pre, curr = None, list2
        while curr:
            temp = curr.next
            curr.next = pre
            pre = curr
            curr = temp

        list1 = list1.next
        list2 = pre
        tail = head
        while list1 and list2:
            tail.next = list2
            list2 = list2.next
            tail = tail.next
            tail.next = list1
            list1 = list1.next
            tail = tail.next
            
        tail.next = list1 or list2
