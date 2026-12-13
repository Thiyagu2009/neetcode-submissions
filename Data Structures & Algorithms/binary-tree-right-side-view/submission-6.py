# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        queue = deque([root])
        result = []
        right_level = []

        while(len(queue)>0):
            right_level = []
            for i in range(len(queue)):
                node = queue.popleft()
                if node is None:
                    break
                right_level.append(node.val)
               
                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)
            if len(right_level)>0:
                result.append(right_level[0])  
        return result
                



        