# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        head = [root]
        result = []

        while len(head) > 0:
            n = len(head)

            for i in range(n):
                curr_node = head[0]
                if curr_node.left:
                    head.append(curr_node.left)
                if curr_node.right:
                    head.append(curr_node.right)
                if i == n-1:
                    result.append(curr_node.val)
                head.pop(0)
                
        return result