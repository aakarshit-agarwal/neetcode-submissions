# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        new_head, new_tail = self.reverse_list_rec(head)
        new_tail.next = None
        return new_head

    def reverse_list_rec(self, node):
        if node.next is None:
            return (node, node)
        
        new_head, curr = self.reverse_list_rec(node.next)
        curr.next = node
        return (new_head, node)

        
