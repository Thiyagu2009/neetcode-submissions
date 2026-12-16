# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_height = 0
        def traverse(root):
            nonlocal max_height
            if root is None:
                return -1

            left_height = 1+ traverse(root.left)
            right_height = 1+ traverse(root.right)
            print(root.val,left_height,right_height)
            max_height = max(max_height, left_height+right_height)
            return max(left_height,right_height)
        
        traverse(root)
        return max_height