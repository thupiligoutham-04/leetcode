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
                return
            if node.val < low:
                return dfs(node.right,low, high)
            elif node.val > high:
                dfs(node.left,low, high)
            else:
                ans[0] += node.val
                dfs(node.left,low, high)
                dfs(node.right,low, high)

        ans = [0]
        dfs(root,low, high)
        return ans[0]