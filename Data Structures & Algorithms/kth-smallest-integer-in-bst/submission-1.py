# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        res = 0
        def dfs(cur):
            if not cur:
                return
                    
            nonlocal cnt, res
            dfs(cur.left)
            if cnt == k:
                return
            
            cnt += 1
            if cnt == k:
                res = cur.val
                return 
            
            dfs(cur.right)
        
        dfs(root)
        return res