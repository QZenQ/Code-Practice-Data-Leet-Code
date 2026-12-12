# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        cn = (root, 1)
        Q = []
        Q.append(cn)

        md = 0
        while Q:
            cn, d = Q.pop(0)
            md = max(d, md)

            if(cn.left):
                Q.append((cn.left, d + 1))
            
            if(cn.right):
                Q.append((cn.right, d + 1))

        return md

