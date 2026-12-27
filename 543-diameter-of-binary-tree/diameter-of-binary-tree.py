# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
        

        def CheckBalance(root):
            if not root:
                return 0

            left = CheckBalance(root.left)
            right = CheckBalance(root.right)
            
            if (left + right) > self.res:
                self.res = (left + right)
           
            return max(left, right) + 1

        CheckBalance(root)
        return self.res
            