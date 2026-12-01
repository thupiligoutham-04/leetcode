# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        q = deque([root])
        level = 0
        while q:
            n = len(q)
            lst = []
            i = -1
            for _ in range(n // 2):
                l, r = q.popleft(), q[i]
                i -= 1
                if l.left: lst.append(l.left)
                if l.right: lst.append(l.right)
                if level % 2:
                    l.val, r.val = r.val, l.val
            n = len(q)
            for _ in range(n):
                l = q.popleft()
                if l.left: lst.append(l.left)
                if l.right: lst.append(l.right)
            level += 1
            q = deque(lst)
        return root
