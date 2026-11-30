# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next

        self.head = head

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None

            mid = (left + right) // 2
            left_child = build(left, mid - 1)

            root = TreeNode(self.head.val)
            self.head = self.head.next
            root.left = left_child
            root.right = build(mid + 1, right)

            return root

        return build(0, n - 1)