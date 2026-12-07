# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        # # easy/intuitive - DFS recursive
        # if not root: return 0
        # return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1

        # neetcode - BFS iterative
        if not root: return 0

        q = deque([root])
        levels = 0
        while len(q) > 0:
            # per leevel
            for i in range(len(q)):
                node = q.pop() # popleft?
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            levels += 1
        return levels

        # neetcode - DFS iterative

