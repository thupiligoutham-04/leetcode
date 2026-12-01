# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if not root:
            return 0
        def dfs(node, low, high):
            if not node:
                return 0
            if node.val < low:
                return dfs(node.right,low, high)
            elif node.val > high:
                dfs(node.left,low, high)
            return (node.val if low <= node.val <= high else 0) + dfs(node.left,low, high) + dfs(node.right,low, high)

        return dfs(root,low, high)