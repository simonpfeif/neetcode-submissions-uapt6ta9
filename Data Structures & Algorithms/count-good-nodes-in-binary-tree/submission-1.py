# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(greatest, cur):
            if not cur:
                return 0
            
            if greatest <= cur.val:
                return 1 + dfs(cur.val, cur.left) + dfs(cur.val, cur.right)
            return dfs(greatest, cur.left) + dfs(greatest, cur.right)
        

        return dfs(-101, root)