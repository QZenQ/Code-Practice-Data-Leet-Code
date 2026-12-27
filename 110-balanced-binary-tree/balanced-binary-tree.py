# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.res = True
        

        def CheckBalance(root):
            if not root:
                return 0

            left = CheckBalance(root.left)
            right = CheckBalance(root.right)
            self.res = not (abs(left - right) > 1) and self.res
            print(self.res)
            print(root.val)
            print(left)
            print(right)

            return max(left, right) + 1

        CheckBalance(root)
        return self.res
            