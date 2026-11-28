# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        q = collections.deque()
        q.append(root)
        result = 0
        while q:
            lenQ = len(q)
            
            for i in range(lenQ):
                node = q.popleft()

                if node.left and not node.left.left and not node.left.right:
                    result += node.left.val
                
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return result
                
