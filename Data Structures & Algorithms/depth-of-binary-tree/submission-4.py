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

        # # neetcode - BFS iterative
        # if not root: return 0

        # q = deque([root])
        # levels = 0
        # while len(q) > 0:
        #     print(levels, [i.val for i in q])
        #     # per leevel
        #     for i in range(len(q)):
        #         node = q.popleft() # must be popleft so taking form left (otherwise mutates it mid loop!)
        #         if node.left: q.append(node.left)
        #         if node.right: q.append(node.right)
        #     levels += 1
        # return levels

        # neetcode - DFS iterative
        stack = [[root, 1]]
        maxDepth = 0

        while stack:
            node, depth = stack.pop() # pops from right bc stack

            if node:
                maxDepth = max(maxDepth, depth)
                stack.append([node.left, depth + 1]) # also append to right bc stack
                stack.append([node.right, depth + 1])
        return maxDepth

