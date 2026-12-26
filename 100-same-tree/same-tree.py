# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        Q = [(p, q)]
        
        while Q:
            
            p, q = Q.pop()
            if not p and not q:
                continue
            if not p or not q or p.val != q.val:
                return False   

            print(p.val)       
            print(q.val)
            

            Q.append((p.left, q.left))
            Q.append((p.right, q.right))
        
        return True
            