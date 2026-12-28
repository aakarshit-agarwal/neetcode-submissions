# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        current = root
        result = None
        while current:
            if not current.left:
                k -= 1
                if k == 0:
                    result = current.val 
                current = current.right

            else:
                IP = current.left
                while IP.right and IP.right != current:
                    IP = IP.right
                if not IP.right:
                    IP.right = current
                    current = current.left
                else:
                    IP.right = None
                    k -= 1
                    if k == 0:
                        result = current.val
                    current = current.right

        return result
            