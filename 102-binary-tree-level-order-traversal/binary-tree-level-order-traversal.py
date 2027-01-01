# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        
        if root.left is None and root.right is None:
            return [[root.val]]

        result = []
        queue = collections.deque()

        queue.append(root)

        while queue:
            level_size = len(queue)
            level_arr = []
            for _ in range(level_size):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
                level_arr.append(node.val)
            
            result.append(level_arr)

        return result