# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        head = root
        queue = [root]
        result = []

        while len(queue) > 0:
            n = len(queue)
            this_level = []
            for i in range(n):
                current = queue[0]
                this_level.append(current.val)
                if current.left:
                    queue.append(current.left)
                if current.right:
                    queue.append(current.right)
                queue.pop(0)

            result.append(this_level)

        return result