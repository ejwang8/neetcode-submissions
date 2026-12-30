# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, maxVal):
            if not node: # if null, aka reach branch
                return 0

            res = 0
            maxVal = max(maxVal, node.val)
            # call on left and right subtrees
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)
            # add 1 whether curr node is good or not
            res += 1 if node.val >= maxVal else 0

            return res
        return dfs(root, -100)
