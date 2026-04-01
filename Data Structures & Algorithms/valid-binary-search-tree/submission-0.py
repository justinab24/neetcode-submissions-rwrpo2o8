# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = [(root, float('-inf'), float('inf'))]
        while stack:
            node, lbound, ubound = stack.pop()
            if node:
                if node.val <= lbound or node.val >= ubound:
                    return False
                stack.append((node.left, lbound, node.val))
                stack.append((node.right, node.val, ubound))
        return True