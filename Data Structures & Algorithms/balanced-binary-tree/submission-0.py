# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        self.isBalanced = True
        
        def getHeight(node):

            if not node: return 0

            left = getHeight(node.left)
            right = getHeight(node.right)

            print(node.val, left, right, left - right)
            if (left - right) > 1 or (left - right) < -1: self.isBalanced = False

            return max(left, right) + 1
        
        getHeight(root)
        return self.isBalanced
