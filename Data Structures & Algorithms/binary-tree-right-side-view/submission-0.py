# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # # starting with just BFS printing out everything
        # queue = collections.deque([root])
        # ret = []
        # while len(queue) > 0:
        #     for i in range(len(queue)):
        #         node = queue.popleft()
        #         if node:
        #             # print(node.val)
        #             queue.append(node.left)
        #             queue.append(node.right)
        # return ret

        queue = collections.deque([root])
        ret = []
        while len(queue) > 0: # per level of tree
            rightSide = None
            for i in range(len(queue)):
                node = queue.popleft()
                if node:
                    # print(node.val)
                    rightSide = node.val
                    queue.append(node.left)
                    queue.append(node.right)
            if rightSide: ret.append(rightSide)
        return ret

