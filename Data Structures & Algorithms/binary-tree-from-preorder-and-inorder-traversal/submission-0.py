# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Preorder: Root    Left    Right
        # Inorder:  Left    Root    Right

        idp = 0
        idi = 0
        def build_tree(limit):
            nonlocal idp, idi
            if idi >= len(inorder):
                return None
            if inorder[idi] == limit:
                idi += 1
                return None

            root = TreeNode(preorder[idp])
            idp += 1
            root.left = build_tree(root.val)
            root.right = build_tree(limit)
            return root

        return build_tree(float('inf'))

