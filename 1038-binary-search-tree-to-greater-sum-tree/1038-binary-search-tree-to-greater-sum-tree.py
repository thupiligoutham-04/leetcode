# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstToGst(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(node: TreeNode | None) -> None:
            if not node:
                return
            dfs(node.right)
            sum[0] = node.val + sum[0]
            node.val = sum[0]
            dfs(node.left)
        sum = [0]
        dfs(root)
        return root
            
        