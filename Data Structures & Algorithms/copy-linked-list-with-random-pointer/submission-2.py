"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes_map = {}
        nodes_map[None] = None

        curr = head
        while curr:
            nodes_map[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            new_curr = nodes_map[curr]
            new_curr.next = nodes_map[curr.next]
            new_curr.random = nodes_map[curr.random]
            curr = curr.next

        return nodes_map[head]