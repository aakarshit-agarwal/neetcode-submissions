# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.dfs(root)[0]


    def dfs(self, root):
        if not root:
            return (True, float('inf'), float('-inf'))
        
        left = self.dfs(root.left)
        right = self.dfs(root.right)

        return (left[0] and right[0] and left[2] < root.val < right[1], min(left[1], root.val), max(right[2], root.val))
