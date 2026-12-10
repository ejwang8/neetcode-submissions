# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.res = 0
        
        # run dfs to give us all the heights recursively/efficiently in O(n), but we want to calculate diameter at each step to update global var maxDiameter, which we will return

        def getHeight(node): # Depth-First Search

            if not node: return 0

            left = getHeight(node.left)
            right = getHeight(node.right)

            self.res = max(self.res, left + right)
            return max(left, right) + 1

        getHeight(root)
        return self.res