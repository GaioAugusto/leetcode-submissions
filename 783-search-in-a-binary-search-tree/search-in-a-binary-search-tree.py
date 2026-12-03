# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        while root.left or root.right:
            if root.val == val:
                return root
            elif root.val > val:
                if root.left:
                    root = root.left
                else:
                    return None
            else:
                if root.right:
                    root = root.right
                else:
                    return None
        
        if root.val == val:
            return root
        return None