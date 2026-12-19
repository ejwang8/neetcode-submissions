# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # # my solution - self variable
        # self.balanced = True
        # def getHeight(node):
        #     if not node: return 0
        #     left = getHeight(node.left)
        #     right = getHeight(node.right)
        #     if (left - right) > 1 or (left - right) < -1: self.balanced = False
        #     return max(left, right) + 1
        # getHeight(root)
        # return self.balanced

        # neetcode solution (better) - returns pair

        def dfs(node): # [bool balanced, int height]
            if not node: return [True, 0]

            left, right = dfs(node.left), dfs(node.right)
            balanced = (left[0] and right[0]
                        and abs(left[1] - right[1]) <= 1)
            return [balanced, max(left[1], right[1]) + 1]

        return dfs(root)[0]




















