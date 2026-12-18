# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        if root == None:
            return[]

        stack = [root]
        new = []

        while stack:
            node = stack.pop()
            new.append(node.val)      

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return new


        

'''class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        stack = [root]
        res = []

        while stack:
            node = stack.pop()        # Take the top node (Root)
            res.append(node.val)      # Record it right away

            if node.right:            # Push RIGHT first (so it waits underneath)
                stack.append(node.right)
            if node.left:             # Push LEFT second (so it gets popped next!)
                stack.append(node.left)

        return res
'''