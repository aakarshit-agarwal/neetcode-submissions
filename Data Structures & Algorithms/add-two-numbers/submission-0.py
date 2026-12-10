# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def rec_reverse(node):
            if not node or not node.next:
                return node
            new_head = rec_reverse(node.next)
            node.next.next = node
            node.next = None
            return new_head

        rev_l1 = l1
        rev_l2 = l2

        new_rev_head = new_rev_l = ListNode(0)
        curr_l1 = rev_l1
        curr_l2 = rev_l2
        carry = 0

        while curr_l1 and curr_l2:
            new_sum = curr_l1.val + curr_l2.val + carry
            carry = new_sum // 10
            new_rev_l.next = ListNode(new_sum % 10)
            new_rev_l = new_rev_l.next
            curr_l1 = curr_l1.next
            curr_l2 = curr_l2.next

        while curr_l1:
            new_sum = curr_l1.val + carry
            carry = new_sum // 10
            new_rev_l.next = ListNode(new_sum % 10)
            new_rev_l = new_rev_l.next
            curr_l1 = curr_l1.next
        
        while curr_l2:
            new_sum = curr_l2.val + carry
            carry = new_sum // 10
            new_rev_l.next = ListNode(new_sum % 10)
            new_rev_l = new_rev_l.next
            curr_l2 = curr_l2.next
        
        if carry > 0:
            new_rev_l.next = ListNode(carry)
            new_rev_l = new_rev_l.next
        
        return new_rev_head.next

