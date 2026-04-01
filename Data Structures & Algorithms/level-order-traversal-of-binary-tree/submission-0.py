# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        temp = []
        queue = deque([(root,0)])
        currLevel = 0
        while queue:
            node, level = queue.popleft()
            if node:
                if level == currLevel:
                    temp.append(node.val)
                else:
                    res.append(temp)
                    currLevel += 1 
                    temp = []
                    temp.append(node.val)
                queue.append((node.left, level + 1))
                queue.append((node.right, level + 1))
        res.append(temp)
        return res