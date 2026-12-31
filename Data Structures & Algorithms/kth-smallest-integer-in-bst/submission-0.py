# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        # iterative (makes more sense to me), with stack
        n = 0
        stack = []
        cur = root

        while True:
            # dive down left
            while cur:
                stack.append(cur)
                cur = cur.left
            
            # pop back up
            cur = stack.pop()

            n += 1 # increment, check if n==k, cur.right
            if n == k: return cur.val
            cur = cur.right
    