# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root, -100)


    def dfs(self, node, highest):
        if not node:
            return 0
        next_high = max(node.val, highest)
        result = 0 if node.val < highest else 1 
        result += self.dfs(node.left, next_high)
        result += self.dfs(node.right, next_high)
    
        return result