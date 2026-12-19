# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        res = True
        
        def getHeight(cur):
            nonlocal res

            if not cur:
                return 0
            
            left = getHeight(cur.left)
            right = getHeight(cur.right)

            if abs(left - right) > 1:
                res = False
            
            return 1 + max(left, right)
        
        getHeight(root)
        return res